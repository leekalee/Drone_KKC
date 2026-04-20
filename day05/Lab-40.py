from djitellopy import Tello
import cv2
import time

tello = Tello()
tello.connect()
print(f"Battery: {tello.get_battery()}%")
tello.streamon()
time.sleep(2)

frame_read = tello.get_frame_read()

DISPLAY_W, DISPLAY_H = 480, 360
center_x = DISPLAY_W // 2
center_y = DISPLAY_H // 2

TARGET_WIDTH = 110
DEADBAND_X = 50
DEADBAND_Y = 40
DEADBAND_W = 20


def follow_face(offset_x, offset_y, face_w):
    yaw_speed = 0
    ud_speed = 0
    fb_speed = 0

    # 1. Поворот (влево-вправо)
    if offset_x < -DEADBAND_X:
        yaw_speed = -30
    elif offset_x > DEADBAND_X:
        yaw_speed = 30

    # 2. Высота (вверх-вниз)
    # Инвертируем: если лицо выше центра (offset_y отрицательный), летим вверх
    if offset_y < -DEADBAND_Y:
        ud_speed = 25
    elif offset_y > DEADBAND_Y:
        ud_speed = -25

    # 3. Дистанция (вперед-назад)
    if face_w > 0:  # Проверяем, что лицо есть
        if face_w < (TARGET_WIDTH - DEADBAND_W):
            fb_speed = 20  # Лицо маленькое - летим вперед
        elif face_w > (TARGET_WIDTH + DEADBAND_W):
            fb_speed = -20  # Лицо большое - летим назад

    # Отправляем все команды разом
    tello.send_rc_control(0, fb_speed, ud_speed, yaw_speed)


face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')


tello.takeoff()
tello.move_up(50)

while True:
    frame_raw = frame_read.frame
    if frame_raw is None: continue

    frame = cv2.cvtColor(frame_raw, cv2.COLOR_RGB2BGR)
    frame = cv2.resize(frame, (DISPLAY_W, DISPLAY_H))

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) > 0:
        (x, y, w, h) = faces[0]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        f_center_x = x + w // 2
        f_center_y = y + h // 2

        off_x = f_center_x - center_x
        off_y = f_center_y - center_y

        # Запускаем функцию слежения
        follow_face(off_x, off_y, w)

        cv2.putText(frame, f"W: {w} OffsetX: {off_x}", (10, 30), 1, 1, (0, 255, 0), 2)
    else:
        # Если лица нет - зависаем на месте
        tello.send_rc_control(0, 0, 0, 0)
        cv2.putText(frame, "No Face Found", (10, 30), 1, 1, (0, 0, 255), 2)

    cv2.imshow('Tello Face Follow', frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        tello.land()
        break
    elif key == ord('t'):
        tello.takeoff()

tello.streamoff()
tello.end()
cv2.destroyAllWindows()