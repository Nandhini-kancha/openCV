import cv2
import random
img=cv2.imread('Assets/smile.jpg',-1)
 

# print(type(img))
print(img.shape)  #height,width,channels
# #print(img)
# print(img[0])
# print(img[257][45:400])

# for i in range(100):
#   for j in range(img.shape[1]):
#     img[i][j]=[random.randint(0,255),random.randint(0,255),random.randint(0,255)]
# cv2.imshow('Image',img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#copy part of the image
tag=img[500:700,500:700]
img[100:300,450:650]=tag
cv2.imshow('part_of_image',tag)
cv2.imshow('Image',img)
cv2.waitKey(0)
cv2.destroyAllWindows()