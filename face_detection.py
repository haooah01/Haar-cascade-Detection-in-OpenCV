from __future__ import print_function
import cv2 as cv
import os

face_cascade_name = os.path.join('data','haarcascades','haarcascade_frontalface_alt.xml')
eyes_cascade_name = os.path.join('data','haarcascades','haarcascade_eye_tree_eyeglasses.xml')

face_cascade = cv.CascadeClassifier()
eyes_cascade = cv.CascadeClassifier()

# Use absolute paths to avoid cv.samples.findFile issues in non-standard working dirs
base_dir = os.path.dirname(os.path.abspath(__file__))
face_cascade_path = os.path.join(base_dir, face_cascade_name)
eyes_cascade_path = os.path.join(base_dir, eyes_cascade_name)
if not face_cascade.load(face_cascade_path):
    print('--(!)Error loading face cascade at', face_cascade_path)
    exit(0)
if not eyes_cascade.load(eyes_cascade_path):
    print('--(!)Error loading eyes cascade at', eyes_cascade_path)
    exit(0)

cap = cv.VideoCapture(0)
if not cap.isOpened():
    print('--(!)Error opening video capture')
    exit(0)

out_path = 'out_detection_python.jpg'
print('Starting Python capture; will save snapshot to', out_path)
for i in range(200):
    ret, frame = cap.read()
    if not ret or frame is None:
        print('Frame read failed, stopping')
        break
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    cv.equalizeHist(gray, gray)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    for (x, y, w, h) in faces:
        center = (x + w//2, y + h//2)
        cv.ellipse(frame, center, (w//2, h//2), 0, 0, 360, (255, 0, 255), 4)
        faceROI = gray[y:y+h, x:x+w]
        eyes = eyes_cascade.detectMultiScale(faceROI)
        for (ex, ey, ew, eh) in eyes:
            eye_center = (x + ex + ew//2, y + ey + eh//2)
            radius = int(round((ew + eh) * 0.25))
            cv.circle(frame, eye_center, radius, (255, 0, 0), 4)
    if i == 50:
        cv.imwrite(out_path, frame)
        print('Saved snapshot to', out_path)
    if cv.waitKey(1) & 0xFF == 27:
        print('ESC pressed, exiting')
        break

cap.release()
cv.destroyAllWindows()
if os.path.exists(out_path):
    print('Output image available at:', os.path.abspath(out_path))
else:
    print('No output image was saved')
