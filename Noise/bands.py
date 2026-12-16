"""Calculate input noise for ideal EEG band edges. Run after model.py."""
import csv
import numpy as np
from model import HERE, solve, ADC_RMS

bands = [('Delta',.5,4,2),('Theta',4,8,6),('Alpha',8,13,10),
         ('Beta',13,30,20),('Gamma',30,100,40),('Gamma subset',30,80,40),
         ('Low gamma',30,50,40),('Upper gamma',50,100,75)]
f = np.unique(np.r_[np.geomspace(.5,100,5001),np.array(bands,dtype=object)[:,1:].astype(float).ravel()])
rows = []

for ohms in (0,10000):
    a = solve('101',ohms,f)
    dec = np.sinc(f/4000)**2*np.sinc(f/1000)/np.sinc(f/4096000)**3
    gain = a[:,0]*dec
    psd = a[:,1:].sum(axis=1)*dec**2 + ADC_RMS[1000]**2/500
    for key,lo,hi,probe in bands:
        ix = np.flatnonzero((f>=lo)&(f<=hi))
        g = gain[np.searchsorted(f,probe)]
        def calc(u):
            return 1e9*np.sqrt(np.trapezoid(psd[u],f[u]))/g
        n = calc(ix)
        assert abs(calc(np.unique(np.r_[ix[::2],ix[-1]]))-n)<.01
        rows.append([key,lo,hi,ohms,probe,round(g,3),round(n,2)])
with (HERE/'Bands.csv').open('w',newline='') as handle:
    w=csv.writer(handle,lineterminator='\n')
    w.writerow(['Band','Low Hz','High Hz','Ohms per source','Calibration Hz','Gain V/V','Input noise incl ADC nV RMS'])
    w.writerows(rows)
