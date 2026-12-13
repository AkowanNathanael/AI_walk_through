import cv2
import numpy as np

img = cv2.imread("s4.png")
if img is None:
    raise FileNotFoundError("Could not load s4.png")

# Mask with image height and width
mask = np.zeros(img.shape[:2], np.uint8)
print(f"{img.shape[0]}, {img.shape[1]}")

cv2.circle(mask, (270, 200), 200, 255, -1)

# Pass mask as a keyword argument (not the 3rd positional argument)
new = cv2.bitwise_and(img, img, mask=mask)

cv2.imshow("img", img)
cv2.waitKey(1000)
# Optional: separate window name so it doesn't overwrite "img"
cv2.imshow("mask", mask)
cv2.waitKey(1500)
cv2.imshow("new", new)
cv2.waitKey(3000)
cv2.destroyAllWindows()
