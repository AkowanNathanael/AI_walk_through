import cv2
import numpy as np
# create image
img = np.zeros((500, 500, 3), dtype="uint8")
cv2.imshow("img", img)
cv2.line(img, (30, 30), (400, 400), (123, 45, 67), 2)
cv2.line(img, (30, 400), (400, 30), (123, 45, 167), 2)
cv2.rectangle(img, (150, 150), (350, 350), (250, 0, 0), 4)  # type:ignore
cv2.imshow("img", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
