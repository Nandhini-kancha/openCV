import cv2
img=cv2.imread('Assets/smile.jpg', -1)
img=cv2.resize(img,(400,400))
#img=cv2.resize(img,(0,0),fx=0.5,fy=0.5)  //halfs the imgae size,if we keep fx-2 fy=2 doubles the image size
img=cv2.rotate(img,cv2.ROTATE_90_COUNTERCLOCKWISE)
cv2.imwrite('new_img.jpg',img)
cv2.imshow('smile',img)
cv2.waitKey(0)
cv2.destroyAllWindows()