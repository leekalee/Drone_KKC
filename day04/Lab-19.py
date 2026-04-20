import cv2
import time
from djitellopy import Tello

tello = Tello()
tello.connect()

battery_level = tello.get_battery()
print(battery_level)

tello.streamon()
frame_read = tello.get_frame_read()
time.sleep(2)

# исправляем цвет (убираем синий оттенок)
resized = cv2.resize(frame_read.frame, (480, 360))
color = cv2.cvtColor(resized, cv2.COLOR_RGB2BGR)

# сохраняем
cv2.imwrite("picture.png", color)

img = cv2.imread("picture.png")
print(img.shape)

cv2.imshow("img", img)
cv2.waitKey(0)

# tello.land()  ← лучше убрать, ты не взлетала
tello.streamoff()