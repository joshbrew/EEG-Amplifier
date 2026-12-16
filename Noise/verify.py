"""Independent gain and thermal-noise checks. Run after model.py."""
import csv
import numpy as np
from model import HERE, solve, profile, K4T, MODES

def parallel(x,y):
    return x*y/(x+y)

def algebra(mode,f,rs=0):
    # Closed-form nominal RC transfer, derived separately from the node solver.
    rf,cf,cin={
        '101':(parallel(4.42e6,1.30e6),660e-12,47e-6),
        '001':(4.42e6,150e-12,47e-6),
        '010':(parallel(4.42e6,357e3),330e-12,parallel(47e-6,1e-6)),
        'FixedEEG':(4.42e6,150e-12,47e-6),
        'FixedEMG':(330e3,330e-12,1e-6)
    }[mode]
    s=2j*np.pi*f
    zm=5000/(1+s*5000e-6)
    vin=136000+rs
    sense=47e6/(47e6+vin)
    ref=(47e6+zm)/(47e6+zm+vin)
    neg=47e6/(47e6+1040)
    first=5.02*(sense+ref*neg)/2
    zf=rf/(1+s*rf*cf)
    stage=zf/(22000+1/(s*cin))
    carrier=.4/(1+s*6000*10e-9)
    rc=1/(1+s*2094*10e-9)
    mag=abs(first*stage*carrier*rc)
    # Thermal noise at first-stage output, with the two correlated midpoint
    # paths combined algebraically. The reference buffer isolates its input.
    req=parallel(vin,47e6)+neg**2*parallel(vin,47e6+zm).real+parallel(1040,47e6)
    rfirst=5.02**2*req+4.02**2*(1000+1000**2/4020)+4020+4020**2/1000
    rd=abs(stage)**2*(rfirst+22000)+zf.real+abs(1+5.02*stage*(sense-neg))**2*zm.real
    ceq=6000/(1+s*6000*10e-9)
    vm=4960/(1+s*4960*1e-6)
    noise=K4T*abs(rc)**2*(rd*abs(carrier)**2+ceq.real+vm.real+2094)
    return mag,noise

if __name__=='__main__':
    f=np.geomspace(.02,2000,200)
    for mode in MODES:
        for rs in (0,10000):
            g,r=algebra(mode,f,rs)
            d=solve(mode,rs,f)
            np.testing.assert_allclose(d[:,0],g,rtol=1e-7)
            np.testing.assert_allclose(d[:,1]+d[:,2],r,rtol=1e-7,atol=1e-28)
    with (HERE/'Results.csv').open(newline='')as fh:
        rows=list(csv.DictReader(fh))
    assert len(rows)==22
    for row in rows:
        if row['Ohms_per_source']=='0':
            rr=profile(row['Mode'],row['Profile'],0,grid=2)
            assert abs(rr[-1]-float(row['Combined_RMS_uV']))<.0001
    print('Independent transfer, Johnson noise and integration checks passed.')
