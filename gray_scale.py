import cv2
img=cv2.imread("../Intro_to_Image/evaluation_metrics.png")
#Convert to Grayscale
imgGray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
cv2.imshow("Image",img)
cv2.imshow("Image Gray",imgGray)
cv2.waitKey(0)
