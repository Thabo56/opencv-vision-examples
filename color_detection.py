import cv2
from cvzone.ColorModule import ColorFinder
import cvzone
from cvzone.Utils import findContours


cap=cv2.VideoCapture(0)

#You set the trackBar=True if you are in debug mode where by you are trying to figure out the hsv value
myColorFinder=ColorFinder(trackBar=False)
hsvVal={'hmin': 33, 'smin': 15, 'vmin': 0, 'hmax': 155, 'smax': 255, 'vmax': 255}

while True:
    success,img=cap.read()
    if not success:
        break
    imgColor,mask=myColorFinder.update(img,hsvVal)
    imgContours,conFound=findContours(img,mask)

    if conFound:
        print(conFound[0]['center'])
    imgStack=cvzone.stackImages([img,imgColor,mask,imgContours],4, 0.5)

    cv2.imshow("Color Detection",imgStack)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break