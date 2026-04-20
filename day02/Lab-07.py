from djitellopy import Tello
myTello = Tello()
myTello.connect()

myTello.takeoff()

heights = [30,40,50]

for heights in heights:
    myTello.move_up(heights)
    myTello.move_down(heights)

myTello.land()