from djitellopy import Tello
import time

tello = Tello()

print("Connect to Tello Drone")
tello.connect()

battery_level = tello.get_battery()
print(f"Battery Level: {battery_level}")

print("Takeoff!")
tello.takeoff()

print("Sleep for 5 seconds")
time.sleep(3)

try:
    print("Flip Right")
    tello.flip_right()
except Exception as e:
    print(f"Flip failed: {e}")

try:
    print("Flip Left")
    tello.flip_left()
except Exception as e:
    print(f"Flip failed: {e}")

print("landing")
tello.land()

print("touchdown.... goodbye")