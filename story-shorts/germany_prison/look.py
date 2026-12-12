import sys, json, cv2, numpy as np, time
from drv import Scene
views = json.loads(sys.argv[1]); out = sys.argv[2]
with Scene() as S:
    ims = []
    for v in views:
        t0 = time.time(); img, _ = S.render(v); ims.append(cv2.resize(img, (360, 640))); print('frame', round(time.time()-t0, 2), 's')
    print('\n'.join(S.logs[-5:]))
cv2.imwrite(out, np.hstack(ims))
