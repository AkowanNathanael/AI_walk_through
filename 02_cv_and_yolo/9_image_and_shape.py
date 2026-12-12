import cv2
import numpy as np
# create balck backgroud
img=np.zeros((500,500,3),dtype="uint8")
# draw line (x1,y1), (x2,y3), (color), 2 is thickness
cv2.line(img,(30,255),(500,400),(23,45,67),5)

cv2.imshow("img",img)
cv2.waitKey(5000)
cv2.destroyAllWindows()