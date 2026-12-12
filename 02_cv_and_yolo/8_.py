import cv2
# read image

img = cv2.imread("s4.png")
print(img.shape)  # type:ignore
crop = img[0:int(img.shape[0]), 0:int(img.shape[1]/2)]  # type:ignore
print(crop.shape)
cv2.imshow("crop", crop)
cv2.waitKey(0)
cv2.destroyAllWindows()
