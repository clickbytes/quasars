"""Scan the Wu and Shen (2022) DR16Q properties catalogue for virial masses that H_E (King's M_max with R_ISCO and eta from the spin) cannot hold.

Usage: python -I scripts/scan_virial.py PATH_TO_dr16q_prop_*.fits[.gz]   (about 1.3 GB, not committed; see scripts/virial_masses.py)
For each quasar with a valid virial mass: lambda = L_bol / (1.26e38 M) capped at 1, then M_max(a, lambda) from physics.king_mmax_spin.
Reports how many need a prograde spin > 0 (M above M_max(a = 0, own lambda)) and how many lie above M_max(a = 0.998, own lambda).
Caveat: single-epoch virial masses scatter by about 0.4 dex, so the high tail is biased upward (Eddington bias); the count is a screen, not a test.
"""
import sys
import numpy as np
from astropy.io import fits
sys.path.insert(0,'src')
from quasars import physics as p
d=fits.open(sys.argv[1],memmap=True)[1].data
lm=np.array(d['LOGMBH'],float); lb=np.array(d['LOGLBOL'],float); le=np.array(d['LOGLEDD_RATIO'],float); z=np.array(d['Z_SYS'],float); err=np.array(d['LOGMBH_ERR'],float)
ok=(lm>5)&(lb>40)&(err>0)&(err<5)
print('rows',len(lm),'with a valid virial mass',ok.sum())
lam=np.clip(10**(lb-np.log10(1.26e38)-lm),1e-4,1.0)
try:
    mm0=p.king_mmax_spin(0.0,lam); mm1=p.king_mmax_spin(0.998,lam); mm1l=p.king_mmax_spin(0.998,1.0)
except Exception as e: print('vector fail',e); raise
m=10**lm
print('M_max(a=0,lam=1)=%.3g, M_max(a=0.998,lam=1)=%.3g'%(p.king_mmax_spin(0.0,1.0),mm1l))
print('need spin >0 (M > M_max(a=0, own lam)):',(ok&(m>mm0)).sum())
print('above M_max(a=0.998, own lam) (H_E violated if mass is right):',(ok&(m>mm1)).sum())
print('above M_max(a=0.998, lam=1):',(ok&(m>mm1l)).sum())
for t in (11.0,11.25,11.5): print('logM >',t,(ok&(lm>t)).sum())
idx=np.where(ok&(m>mm1))[0]
mw=np.char.strip(d['SDSS_NAME'].astype(str))
order=idx[np.argsort(-(m[idx]/mm1[idx]))][:15]
for i in order: print(mw[i],'z=%.2f logM=%.2f+-%.2f lam=%.3f Mmax(.998,lam)=%.3g ratio=%.2f lines: HB=%.1f MgII=%.1f CIV=%.1f'%(z[i],lm[i],err[i],lam[i],mm1[i],m[i]/mm1[i],d['LOGMBH_HB'][i],d['LOGMBH_MGII'][i],d['LOGMBH_CIV'][i]))
print('--- the quasars that need spin > 0 at their own lambda')
idx=np.where(ok&(m>mm0))[0]
rows=[]
for i in idx:
    s=p.spin_needed(m[i],lam[i]); rows.append((s if s is not None else 9,i))
for s,i in sorted(rows,reverse=True):
    line='HB' if d['LOGMBH_HB'][i]>0 else ('MgII' if d['LOGMBH_MGII'][i]>0 else 'CIV')
    print('%s z=%.2f logM=%.2f+-%.2f logLbol=%.2f lam=%.3f spin=%.2f line=%s'%(mw[i],z[i],lm[i],err[i],lb[i],lam[i],s,line))
import collections
print(collections.Counter(('HB' if d['LOGMBH_HB'][i]>0 else ('MgII' if d['LOGMBH_MGII'][i]>0 else 'CIV')) for i in idx))
