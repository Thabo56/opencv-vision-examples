import cv2
import cvzone
import numpy as np
import cvzone.Utils
from cvzone.Utils import findContours

img=cv2.imread("image.jpeg")

#We have to do some processing in order for us to easily detect the shapes
#We have to convert to grayscale
imgGray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
#First thing in order for us to see the shapes of our images we have to detect the edges
imgCanny=cv2.Canny(imgGray,50,150)
#One problem is that the lines of the images double themselves
imgDilated=cv2.dilate(imgCanny,np.ones((5,5),np.uint8),iterations=1)

# We have to find contour which are edges

imgContours,conFound=findContours(img,imgDilated,filter=[3,4],drawCon=True)

print(conFound[0]['bbox'])

imgStack=cvzone.stackImages([img,imgGray,imgCanny,imgDilated,imgContours],3, 0.4)


cv2.imshow("Image",imgStack)
cv2.waitKey(0)