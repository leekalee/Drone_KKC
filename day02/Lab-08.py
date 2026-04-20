from djitellopy import Tello

myTello = Tello()
myTello.connect()

myTello.takeoff()

for _ in range(2):
    for _ in range(3):
        myTello.move_forward(40)
    myTello.rotate_clockwise(180)

myTello.land()