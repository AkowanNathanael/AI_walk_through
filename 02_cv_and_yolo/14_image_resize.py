import cv2 as cv
import numpy as np
img1 = cv.imread("s4.png")
img2 = cv.imread("./top_skills.png")
img1 = cv.resize(img1, (200, 200))  # type:ignore
img2 = cv.resize(img2, (200, 200))  # type:ignore
b=cv.addWeighted(img1, 0.5, img2, 0.5,0)  # type:ignore
# cv.blendLinear(img1,img2,) #type:ignore
cv.imshow("b",b)
cv.waitKey(0)
cv.destroyAllWindows()
