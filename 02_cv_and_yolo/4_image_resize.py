import cv2
# read image
img = cv2.imread("s4.png")
resized_image = cv2.resize(img, (90, 100))  # type:ignore
cv2.imshow("resize", resized_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
