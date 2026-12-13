import cv2 as cv
import numpy as np

img1 = cv.imread("s4.png")
if img1 is None:
    raise FileNotFoundError("Could not load s4.png")

rows, cols = img1.shape[:2]

# Build rotation + scale matrix (angle=50 deg counter-clockwise, scale=1.3)
M = cv.getRotationMatrix2D((cols / 2, rows / 2), 50, 1.3)

# Optional: combine your translation (tx=100, ty=50) into the same matrix
M[0, 2] += 100.0
M[1, 2] += 50.0

# Capture the returned image and pass (width, height) as (cols, rows)
warped = cv.warpAffine(img1, M, (cols, rows))

cv.imshow("w", warped)
cv.waitKey(0)
cv.destroyAllWindows()
