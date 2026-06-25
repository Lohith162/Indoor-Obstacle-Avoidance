import cv2
from obstacle_detection import detect_obstacles
img=cv2.imread('sample_room.jpg')
if img is None: raise SystemExit('Place sample_room.jpg in this folder')
out=detect_obstacles(img)
cv2.imwrite('output.jpg',out)
cv2.imshow('Obstacle Detection',out)
cv2.waitKey(0)
cv2.destroyAllWindows()
