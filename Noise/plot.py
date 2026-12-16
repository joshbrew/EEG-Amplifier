"""Rebuild the README chart with Matplotlib after running model.py."""
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import signal
from model import HERE,solve,PROFILES,ADC_RMS

with (HERE/'Results.csv').open(newline='')as fp:
    runs={r['Profile']:r for r in csv.DictReader(fp) if r['Mode'] in ('101','010') and r['Ohms_per_source']=='0'}
navy='#112F41'
muted='#435F70'
fig=plt.figure(figsize=(12,6.3),facecolor='#f7faf9')
def label(x,y,t,size,color=navy,weight='normal'):
    fig.text(x,y,t,fontsize=size,color=color,fontweight=weight,va='center')
label(.055,.925,'Input noise after band-pass filtering',21,navy,'bold')
label(.055,.858,'Theoretical density referred to the signal and reference contacts, including the ADC estimate',11,muted)
for j,(key,title,c) in enumerate([('EEG45','EEG', '#00756b'),('Gamma','Gamma','#3259a1'),('EEG100','Wide EEG','#794790'),('EMG','EMG','#ae4a20')]):
    r=runs[key]
    p=PROFILES[key]
    fs=p['sps']
    lo,hi=p['low_Hz'],p['high_Hz']
    f=np.geomspace(lo*.55,hi*1.4,1500)
    s=solve(r['Mode'],0,f)
    dec=np.sinc(f/4000)**2*np.sinc(f/fs)/np.sinc(f/4096000)**3
    dsp=abs(signal.sosfreqz(p['sos'],worN=f,fs=fs)[1])
    psd=s[:,1:].sum(axis=1)*dec**2+ADC_RMS[fs]**2/(fs/2)
    density=1e9*np.sqrt(psd)*dsp/float(r['Gain_V_per_V'])
    x=.081+.485*(j%2)
    y=.512-.352*(j//2)
    ax=fig.add_axes([x,y,.374,.205])
    label(x,y+.245,f'{title}   {lo}–{hi} Hz',12,navy,'bold')
    label(x+.248,y+.245,f"{float(r['Combined_RMS_uV']):.2f} µV RMS",11,c,'bold')
    ax.set_xscale('log')
    ax.set_xlim(f[0],f[-1])
    ax.set_ylim(0,[380,110,540,130][j])
    ax.axvspan(lo,hi,color=c,alpha=.07)
    ax.plot(f,density,color=c,lw=2.1)
    xt=([1,3,10,20,45],[20,30,40,50,60],[.5,2,10,40,100],[20,50,100,200,450])[j]
    ax.set_xticks(xt,labels=[str(i)for i in xt])
    ax.minorticks_off()
    ax.set_ylabel('nV/√Hz',fontsize=9,color=muted)
    ax.grid(color='#d9e4e5',linewidth=.6)
    ax.tick_params(labelsize=9,colors=muted,length=0,pad=5)
    for spine in ax.spines.values():spine.set_color('#bdcfcf')
label(.055,.058,'Frequency in Hz on logarithmic axes   •   Vertical scales differ   •   EEG 101 and EMG 010   •   Ideal sources at 300 K',10,muted)
fig.savefig(HERE/'BandNoise.png',dpi=155)
