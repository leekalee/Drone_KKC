import cv2

src = cv2.imread('Lena.png')

# Create Objects
cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
'haarcascade_frontalface_default.xml'
classifier = cv2.CascadeClassifier(cascade_path)

# Detecting faces in the input image
faces = classifier.detectMultiScale(src)

# draw a rectangle by taking (x,y,w,h) for each row
for (x, y, w, h) in faces:
    cv2.rectangle(src, (x, y, w, h), (0, 225, 0), 4)

cv2.imshow('src', src)
cv2.waitKey(0)
cv2.destroyAllWindows()