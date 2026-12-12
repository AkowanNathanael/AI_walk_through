import cv2
img = cv2.imread("s4.png")
# conver to grey
grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # type:ignore
cv2.imshow("gray",grey)
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # type ignore # type:ignore
cv2.imshow("rgb",rgb)
cv2.waitKey()
cv2.destroyAllWindows()