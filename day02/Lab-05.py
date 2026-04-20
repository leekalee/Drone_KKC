from djitellopy import Tello

print("Create Tello object")
tello = Tello()

print("Connect to Tello Drone")
tello.connect()

battery_level = tello.get_battery()
print(f"Battery Level: {battery_level}")

print("Takeoff!")
tello.takeoff()

print("Move Forward")
tello.move_forward(40) # 40 cm

print("Move Backwards")
tello.move_back(40)

print("landing")
tello.land()