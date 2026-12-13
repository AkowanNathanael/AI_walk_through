import cv2 as cv
import numpy as np

img1 = cv.imread("s4.png")
if img1 is None:
    raise FileNotFoundError("Could not load s4.png")

cv.imshow("w", cv.flip(img1, 1))
cv.waitKey(1500)
cv.imshow("w", cv.flip(img1, 0))
cv.waitKey(1500)
cv.imshow("both", cv.flip(img1, -1))
cv.waitKey(1500)
cv.destroyAllWindows()
