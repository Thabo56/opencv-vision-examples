import cv2

img=cv2.imread("../Intro_to_image/evaluation_metrics.png")

#If you wanna Crop an image you should use the pixel values
#e.g [y1,y2,x1,x2]

imgCrop=img[100:200,50:200]
cv2.imshow("Image",img)
cv2.imshow("Image Crop",imgCrop)
cv2.waitKey(0)