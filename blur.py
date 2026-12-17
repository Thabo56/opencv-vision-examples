import cv2

img=cv2.imread("../Intro_to_image/evaluation_metrics.png")
imgBlur=cv2.GaussianBlur(img,(3,3),0)


cv2.imshow("Image",img)
cv2.imshow("Image Blur",imgBlur)
cv2.waitKey(0)