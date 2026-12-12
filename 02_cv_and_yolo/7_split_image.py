import cv2
img =cv2.imread("s4.png")
# split image to 3 chanels
b,g,r=cv2.split(img)
cv2.imshow("b",b)
cv2.imshow("g",g)
cv2.imshow("r",r)
# ?merge images
merge=cv2.merge(b,g,r) #type:ignore
cv2.imshow("merge",merge)
cv2.waitKey(0)
cv2.destroyAllWindows()
