import cv2
# read an image and stire in variable
img=cv2.imread("./s4.png")
cv2.imwrite("new_image.png",img) #type:ignore
cv2.waitKey(0)
cv2.destroyAllWindows()