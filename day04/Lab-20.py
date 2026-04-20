from djitellopy import Tello
import cv2
import time

tello = Tello()
tello.connect()

battery_level = tello.get_battery()
print(f"Battery: {battery_level}%")

print("Turn Video Stream On")
tello.streamon()
frame_read = tello.get_frame_read()
time.sleep(2)
tello.takeoff()

while True:
    tello_video_image = frame_read.frame

    if tello_video_image is None:
        continue

    resized = cv2.resize(frame_read.frame, (480, 360))
    color = cv2.cvtColor(resized, cv2.COLOR_RGB2BGR)

    cv2.imshow("TelloVideo", color)

    if cv2.waitKey(0) & 0xFF == ord('q'):
        break

tello.land()
tello.streamoff()
cv2.destroyAllWindows()