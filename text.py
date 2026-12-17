import cv2

img=cv2.imread("../Intro_to_image/evaluation_metrics.png")
cv2.putText(img,"Hello From CVZone",(350,100),cv2.FONT_HERSHEY_DUPLEX,1, (0,200,0),10)

cv2.imshow("Image",img)
cv2.waitKey(0)

