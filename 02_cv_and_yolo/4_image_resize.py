import cv2
# read image
img = cv2.imread("s4.png")
resized_image = cv2.resize(img, (90, 100))  # type:ignore
cv2.imshow("resize", resized_image)
# scaling image
scaled=cv2.resize(img,(200,230),fx=0.5,fy=0.5) #type:ignore
cv2.imshow("image", scaled)
cv2.waitKey(0)
cv2.destroyAllWindows()
