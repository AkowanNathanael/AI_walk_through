import cv2 as cv
import numpy as np
img1 = cv.imread("s4.png")
r,c=img1.shape[:2] #type:ignore
m=np.float32([[1.0,0.0,100.0],[0.0,1.0,50.0]] ) #type:ignore
cv.warpAffine(img1,m,(c,r)) #type:ignore
cv.imshow("w", img1) #type:ignore
cv.waitKey(0)
cv.destroyAllWindows()
