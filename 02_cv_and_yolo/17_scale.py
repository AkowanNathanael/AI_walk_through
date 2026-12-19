import cv2 as cv
import numpy as np
img1 = cv.imread("s4.png")
r=cv.resize(img1,(100,100),fx=0.9,fy=0.5) #type:ignore
cv.imshow("w", r)
cv.waitKey(0)
cv.destroyAllWindows()
