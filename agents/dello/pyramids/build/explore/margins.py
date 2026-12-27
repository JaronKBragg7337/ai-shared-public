import sys; sys.path.insert(0,'.')
from rz import R
import zipfile,os
z=zipfile.ZipFile(R('https://hs.pangaea.de/Maps/Global_Ice_Sheets/Gowan_ice_reconstruction.zip'))
os.makedirs('ice/m',exist_ok=True)
for reg in ('North_America','Eurasia','Antarctica','Patagonia'):
    for t in range(0,25001,2500):
        n=f'ice_reconstruction/margins/{reg}/{t}.gmt'
        try: b=z.read(n)
        except KeyError: print('none',n); continue
        open(f'ice/m/{reg}_{t}.gmt','wb').write(b)
        if t in(0,20000): print(n,len(b),b[:420])
