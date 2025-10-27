
import os, cv2, numpy as np
files = [
    r'd:\Documents-D\VS Code\Haar-cascade Detection in OpenCV\car3.jpg',
    r'd:\Documents-D\VS Code\Haar-cascade Detection in OpenCV\pictures\staticcars.png'
]
print('cv2.__version__', cv2.__version__)
for p in files:
    print(f'Checking: {p}')
    print('  exists:', os.path.exists(p))
    try:
        print('  haveImageReader:', cv2.haveImageReader(p))
    except Exception as e:
        print('  haveImageReader error:', e)
    try:
        s = os.stat(p).st_size
        print('  stat size:', s)
    except Exception as e:
        print('  stat error:', e)
    try:
        with open(p,'rb') as f:
            data = f.read(64)
            print('  first8:', data[:8])
    except Exception as e:
        print('  read error:', e)
    try:
        arr = np.fromfile(p, dtype=np.uint8)
        print('  fromfile len:', arr.size)
        img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        print('  imdecode None?', img is None)
        if img is not None:
            print('  shape:', img.shape)
    except Exception as e:
        print('  imdecode error:', e)
