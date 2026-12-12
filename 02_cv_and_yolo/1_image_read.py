import cv2
# read image and store in variable
img = cv2.imread("s4.png")
# display image
cv2.imshow("my image", img)  # type:ignore
# and display for 5 seconds
cv2.waitKey(5)
# infinite display of image
# cv2.waitKey(0)
# closes all GUI windows opened
cv2.destroyAllWindows()
