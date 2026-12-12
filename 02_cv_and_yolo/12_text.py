import cv2
import numpy as np
img = np.zeros((300, 300, 3), dtype="uint8")
cv2.putText(img, "UESTC", (100, 130), cv2.FONT_HERSHEY_PLAIN,2,(123,67,56),1)  # type:ignore
cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
