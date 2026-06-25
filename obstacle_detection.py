import cv2, numpy as np

def detect_obstacles(image):
 gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
 blur=cv2.GaussianBlur(gray,(5,5),0)
 edges=cv2.Canny(blur,50,150)
 edges=cv2.dilate(edges,np.ones((3,3),np.uint8),1)
 contours,_=cv2.findContours(edges,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
 out=image.copy()
 for c in contours:
  if cv2.contourArea(c)>500:
   x,y,w,h=cv2.boundingRect(c)
   cv2.rectangle(out,(x,y),(x+w,y+h),(0,255,0),2)
   cv2.putText(out,'Obstacle',(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,0,255),2)
 return out
