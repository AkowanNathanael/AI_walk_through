import cv2
img=cv2.imread("s4.png") #type:ignore
print(img.shape) #type:ignore
print(img.size) #type:ignore
# now crop image using array slicing
crop=img[30:150,300:450]
cv2.imshow("crop", crop)
cv2.waitKey(0)
cv2.destroyAllWindows()