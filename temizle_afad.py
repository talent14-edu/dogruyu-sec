import cv2, numpy as np, sys
src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
mask = np.zeros(im.shape[:2], np.uint8)
# (x0,y0,x1,y1, V-threshold, S-max)
regions = [(1090,80,1600,160, 175, 120),   # "Doğru Eşyaları Seç!"
           (490,690,730,790, 200, 90),     # "AFAD"
           (1080,730,1610,790, 170, 120)]  # "Yanlış eşya 5 puan düşürür!"
for x0,y0,x1,y1,v,s in regions:
    sub = hsv[y0:y1, x0:x1]
    m = ((sub[...,2] > v) & (sub[...,1] < s)).astype(np.uint8)*255
    m = cv2.dilate(m, np.ones((9,9),np.uint8), 3)
    mask[y0:y1, x0:x1] = np.maximum(mask[y0:y1, x0:x1], m)
res = cv2.inpaint(im, mask, 15, cv2.INPAINT_TELEA)
cv2.imwrite(out, res)
cv2.imwrite(out.replace('.png','_mask.png'), mask)
