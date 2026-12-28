# pole.py <etopo .nc from NOAA CoastWatch ERDDAP, etopo180, 84N to 90N> <out.png>
# The map tiles stop at 85.05 degrees north. This makes the round piece that covers the pole: looking straight down, 5.6 degrees from the middle to each side.
# Heights are packed the same way as the terrain tiles: red*256 + green + blue/256 - 32768.
import sys, numpy as np
from scipy.io import netcdf_file
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image
f = netcdf_file(sys.argv[1], 'r', mmap=False); h = f.variables['altitude'].data.astype(float); la = f.variables['latitude'].data; lo = f.variables['longitude'].data
N, S = 384, 5.6; a = (np.arange(N) + .5) / N * 2 * S - S; U, V = np.meshgrid(a, a); c = np.hypot(U, V); L = np.degrees(np.arctan2(V, U))
y = (np.minimum(90, 90 - c) - la[0]) / (la[1] - la[0]); x = (L - lo[0]) / (lo[1] - lo[0]); y = np.maximum(y, 0)
H = map_coordinates(np.where(np.isfinite(h), h, 0), [y, x], order=1, mode='nearest'); H = np.round(gaussian_filter(H, .7) / 3) * 3
q = np.clip(H + 32768, 0, 65535).astype(int); im = np.zeros((N, N, 3), np.uint8); im[..., 0] = q >> 8; im[..., 1] = q & 255
Image.fromarray(im).save(sys.argv[2], optimize=True); print(N, H.min(), H.max(), 'middle', H[N // 2, N // 2])
