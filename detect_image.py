from __future__ import print_function
import cv2 as cv
import os

BASE = os.path.dirname(os.path.abspath(__file__))
CASCADE_FACE = os.path.join(BASE, 'data','haarcascades','haarcascade_frontalface_alt.xml')
CASCADE_EYES = os.path.join(BASE, 'data','haarcascades','haarcascade_eye_tree_eyeglasses.xml')
# prefer car3.jpg if present, otherwise fall back to pictures/staticcars.png
input1 = os.path.join(BASE, 'car3.jpg')
input2 = os.path.join(BASE, 'pictures', 'staticcars.png')
if os.path.exists(input1):
    INPUT = input1
else:
    INPUT = input2
OUTPUT = os.path.join(BASE, 'out_detection_image.jpg')

face_cascade = cv.CascadeClassifier(CASCADE_FACE)
eyes_cascade = cv.CascadeClassifier(CASCADE_EYES)
if face_cascade.empty():
    print('Error loading face cascade from', CASCADE_FACE)
    exit(1)
if eyes_cascade.empty():
    print('Error loading eyes cascade from', CASCADE_EYES)
    exit(1)

img = cv.imread(INPUT)
if img is None:
    print('Could not open input image at', INPUT)
    exit(1)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.equalizeHist(gray, gray)
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
for (x, y, w, h) in faces:
    center = (x + w//2, y + h//2)
    cv.ellipse(img, center, (w//2, h//2), 0, 0, 360, (255, 0, 255), 4)
    faceROI = gray[y:y+h, x:x+w]
    eyes = eyes_cascade.detectMultiScale(faceROI)
    for (ex, ey, ew, eh) in eyes:
        eye_center = (x + ex + ew//2, y + ey + eh//2)
        radius = int(round((ew + eh) * 0.25))
        cv.circle(img, eye_center, radius, (255, 0, 0), 4)

cv.imwrite(OUTPUT, img)
print('Saved detection image to', OUTPUT)
