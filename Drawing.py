import numpy as np
import cv2

cap =cv2.VideoCapture(0)

while True:
  ret,frame =cap.read()
  width=int(cap.get(3))   #3 represents width ---this line gets width of the captured video
  height=int(cap.get(4))  #4 represents height

  img=cv2.line(frame,(0,0),(width,height),(255,0,0),10)
  #  line(src image,starting pt,ending pt,color,line thickness)
  img=cv2.line(img,(0,height),(width,0),(255,255,0),5)


  #drawing Rectangles
  img=cv2.rectangle(img,(100,100),(200,200),(128,128,128),5)
  #(src,center position,radius,color,thickness)
  
  #drawing circle
  img=cv2.circle(img,(300,300),60,(0,0,255),-1)
  
  #drawing text
  font=cv2.FONT_HERSHEY_SIMPLEX
  img=cv2.putText(img,'Nandhu',(200,height-10),font,1,(0,0,0),5,cv2.LINE_AA)
  cv2.imshow('frame',img)

  if cv2.waitKey(1) ==ord('q'):
    break

cap.release()
cv2.destroyAllWindows()