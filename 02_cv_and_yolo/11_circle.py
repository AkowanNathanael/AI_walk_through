import cv2
import numpy as np
img = np.zeros((500, 500, 3), dtype="uint8")
cv2.line(img, (0, 0), (500, 500), (34, 56, 78), 4)
cv2.line(img, (0, 500), (500, 0), (34, 56, 78), 4)
cv2.rectangle(img, (150, 150), (350, 350), (90, 45, 67), 2)
cv2.circle(img, (255, 255), 255, (34, 67, 89), 2)
cv2.imshow("img", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
