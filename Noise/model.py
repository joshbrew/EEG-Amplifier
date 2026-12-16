"""Calculate one-channel differential noise from the EAGLE board values.
Run python model.py in any working directory. Requires NumPy 2 and SciPy.
See README.md for sources, approximations and interpretation.
"""
import csv
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from scipy import signal

HERE = Path(__file__).resolve().parent
CAD = HERE.parent / 'CAD' / 'ActiveElectrodes'
PROFILES = json.loads((HERE/'Profiles.json').read_text())
HEAD_NOISE = (8.5, 0., 70.)  # nV/sqrt(Hz), flicker coefficient, fA/sqrt(Hz)
K4T = 4 * 1.380649e-23 * 300
ADC_RMS = {1000:3.38e-6, 4000:5.35e-6}
MODES = {'101':'Electrode','001':'Electrode','010':'Electrode',
         'FixedEEG':'FixedEEG','FixedEMG':'FixedEMG'}

def value(s):
    a, unit, b = re.fullmatch(r'(\d+(?:\.\d+)?)([RkMpun]?)(\d*)',s.split()[0]).groups()
    return float(a+('.'+b if b else '')) * {'':1,'R':1,'k':1e3,'M':1e6,'p':1e-12,'n':1e-9,'u':1e-6}[unit]

def board(name):
    doc=ET.parse(CAD/name/(name+'.brd'))
    nets={(t.get('element'),t.get('pad')):n.get('name') for n in doc.findall('.//signal')
          for t in n.findall('contactref')}
    if name != 'Signals':
        expected = 'OPA387DBVR' if name == 'Reference' else 'OPA4387PWR'
        if doc.find(".//element[@name='U1']").get('value') != expected:
            raise ValueError(f"Recheck noise coefficients for {name} U1")
    vals={t.get('name'):value(t.get('value')) for t in doc.findall('.//element')
          if re.fullmatch(r'[RC]Z?\d+',t.get('name'))}
    return nets,vals

def circuit(mode,rs):
    # Each passive contributes an admittance and, for resistors, a Norton source.
    passives=[]
    amps=[]
    def part(tag,x,y,kind,v):
        if x!=y: passives.append((tag,x,y,kind,v))
    for key,name,devices,refs in [
        ('head',MODES[mode],[('U1',1,3,2),('U1',7,5,6),('U1',8,10,9),('U1',14,12,13)],None),
        ('ref','Reference',[('U1',1,3,4)],'R1 R2 R3 R4 R5 R6 C2'),
        ('carrier','Signals',[('U1',1,3,2),('U2',1,3,4)],'R1 R2 R3 R13 R14 R15 R16 C1 C6')]:
        net,vals=board(name)
        alias={'VDD':'0','VREF':'0','GND':'0','DIV5':'0','VHEAD':'0','AV':'0','V5':'0'}
        alias.update({'head':{'SIG_P':'sense','SIG_N':'bus','AOUT':'amp'},
                      'ref':{'EP':'reference','OUT':'bus'},
                      'carrier':{'OUT0':'amp','EEGP':'p','VM':'n'}}[key])
        def node(r,i):
            n=net[r,str(i)]
            if mode=='010' and key=='head':
                if n=='BR2': return 'amp'
                if (r,i) in [('CZ3',1),('R7',2)]: return 'before_CZ3'
            return alias.get(n,key+'_'+n)
        for r in (refs.split() if refs else vals):
            if r in ('RZ1','CZ1') and mode!='101':continue
            if r in ('RZ2','CZ2','CZ3') and mode!='010':continue
            part(key,node(r,1),node(r,2),r[0],vals[r])
        for r,out,plus,minus in devices:
            amps.append((key,node(r,out),node(r,plus),node(r,minus)))
    # BLE 6 Node channel 0, R10/R11 and C8. Other channels unloaded in this model.
    part('carrier','p','ap','R',1000)
    part('carrier','n','an','R',1000)
    part('carrier','ap','an','C',10e-9)
    if rs:
        part('source','sense','S','R',rs)
        part('source','reference','T','R',rs)
        fixed={'0':0,'S':.5,'T':-.5}
    else: fixed={'0':0,'sense':.5,'reference':-.5}
    return passives,amps,fixed

def solve(mode,rs,f):
    """Return differential analog gain and separate output noise PSDs in V²/Hz."""
    parts,amps,fixed=circuit(mode,rs)
    nodes=sorted({t for _,x,y,_,_ in parts for t in (x,y)} |
                 {t for _,x,y,z in amps for t in (x,y,z)})
    ix={n:j for j,n in enumerate(n for n in nodes if n not in fixed)}
    rows={o for _,o,_,_ in amps}
    # Output equations of ideal amps constrain their input voltage difference.
    # The corresponding output current is free. One transpose solve gives all
    # source-to-output transfers, including the shared midpoint noise paths.
    def solve_chunk(freq):
        A=np.zeros((len(freq),len(ix),len(ix)),complex)
        rhs=np.zeros((len(freq),len(ix)),complex)
        def stamp(r,t,g):
            if t in fixed:rhs[:,ix[r]]-=g*fixed[t]
            else:A[:,ix[r],ix[t]]+=g
        for _,x,y,k,v in parts:
            g=1/v if k=='R' else 2j*np.pi*freq*v
            for r,t in [(x,y),(y,x)]:
                if r in ix and r not in rows:
                    stamp(r,r,g)
                    stamp(r,t,-g)
        for _,o,p,m in amps:
            stamp(o,p,1)
            stamp(o,m,-1)
        pick=np.zeros(len(ix))
        pick[ix['ap']]=1
        pick[ix['an']]=-1
        adj=np.linalg.solve(A.transpose(0,2,1),pick)
        def current(x):
            return adj[:,ix[x]] if x in ix and x not in rows else 0.
        gain=(adj*rhs).sum(axis=1)
        psd={k:np.zeros_like(freq) for k in ('resistors','source','head','ref','carrier')}
        for group,x,y,k,v in parts:
            if k=='R':
                psd['source' if group=='source' else 'resistors']+=K4T/v*abs(current(x)-current(y))**2
        for group,o,p,m in amps:
            white,flicker,inoise=(10.,395.,23.) if group=='carrier' else HEAD_NOISE
            en2=(white**2+flicker**2/freq)*1e-18
            psd[group]+=abs(adj[:,ix[o]])**2*en2+(abs(current(p))**2+abs(current(m))**2)*(inoise*1e-15)**2
        return np.column_stack([abs(gain),*psd.values()])
    return np.concatenate([solve_chunk(u) for u in np.array_split(f,1+len(f)//256)])

def profile(mode,key,rs,grid=1):
    p=PROFILES[key]
    lo,hi,fp,fs=(p[k]for k in ('low_Hz','high_Hz','probe_Hz','sps'))
    assert fs*p['osr']==4096000 and p['pga']==1
    # Logarithmic sampling resolves the low-frequency response. Extra samples
    # around both edges include the filter transition regions and stop bands.
    f=np.unique(np.r_[np.geomspace(.0001,fs/2,4000*grid),np.linspace(.6*lo,1.4*lo,400*grid),
                      np.linspace(.8*hi,1.25*hi,800*grid),lo,hi,fp])
    a=solve(mode,rs,f)
    sos=np.array(p['sos'])
    assert np.max(abs(signal.sos2zpk(sos)[1]))<1
    dsp=abs(signal.sosfreqz(sos,worN=f,fs=fs)[1])
    dec=np.sinc(f/4000)**2*np.sinc(f/fs)/np.sinc(f/4096000)**3
    g=a[:,0]*dec*dsp
    probe=g[np.searchsorted(f,fp)]
    assert .84<probe/{'101':91.42,'001':402.26,'010':30.06,'FixedEEG':402.26,'FixedEMG':30.03}[mode]<1.02
    weights=(dec*dsp)**2
    def rms(psd):
        return 1e6*np.sqrt(np.trapezoid(psd,f))/probe
    different=[rms(col*weights)for col in a[:,1:].T]
    analog=np.linalg.norm(different)
    # Separate illustrative ADC contribution assuming spectrally white digital samples.
    adc=rms(dsp**2*ADC_RMS[fs]**2/(fs/2))
    return [mode,key,lo,hi,fs,rs,fp,round(float(probe),4),
            *[round(float(v),6)for v in [*different,analog,adc,np.hypot(analog,adc)]]]

def main():
    results=[]
    for mode in MODES:
        for k in PROFILES:
            if (mode in ('010','FixedEMG'))!=(k=='EMG'):continue
            for rs in (0,10000):results.append(profile(mode,k,rs))
    assert len(results)==22
    with (HERE/'Results.csv').open('w',newline='')as handle:
        w=csv.writer(handle,lineterminator='\n')
        w.writerow('Mode Profile Low_Hz High_Hz SPS Ohms_per_source Probe_Hz Gain_V_per_V Board_resistors_uV Source_resistors_uV Head_opamps_uV Reference_opamp_uV Carrier_opamps_uV Analog_RMS_uV ADC_estimate_uV Combined_RMS_uV'.split())
        w.writerows(results)
    for r in results:
        if r[5]==0:print(r[0],r[1],r[8],r[13],r[15])
if __name__=='__main__':main()
