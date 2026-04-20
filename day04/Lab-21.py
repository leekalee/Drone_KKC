from djitellopy import tello
import cv2
import time

tello = tello.Tello()
tello.connect()

battery_level = tello.get_battery()
print(battery_level)

time.sleep(2)
tello.streamon()

frame_read = tello.get_frame_read()

while True:
    frame = frame_read.frame
    frame = cv2.resize(frame, (360*2, 240*2)) # resize image

    while True:
        frame = frame_read.frame
        if frame is not None:
            cv2.imshow("TelloVideo", frame)
            k = cv2.waitKey(5) & 0xFF
            if k == ord('q'):
                break
            elif k == ord('t'):
                tello.takeoff()
            elif k == ord('u'):
                tello.move_up(50)
            elif k == ord('c'):
                tello.rotate_clockwise(360)
            elif k == ord('l'):
                tello.land()
            else:
                print('no key!')

tello.streamoff()
cv2.destroyWindow('TelloVideo')
cv2.destroyAllWindows()