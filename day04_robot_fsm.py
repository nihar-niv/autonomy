import time

# Initial state
state = "START"

# Fake sensor inputs
obstacle_detected = False
rotation_done = False
failure = False

# counter and rot_counter
rot_counter = 3
counter = 0


while True:
    print(f"\nCURRENT STATE: {state}")

    if state == "START":
        print("Starting robot...")
        state = "MOVE_FORWARD"

    elif state == "MOVE_FORWARD":
        print("Moving forward...")

        if failure:
            print("Failure detected!")
            state = "STOP"
        elif counter == 5 or counter == 15:
            print("Obstacle detected!")
            state = "ROTATE"
        else:
            print("No obstacles, continuing forward.")
            state = "MOVE_FORWARD"

    elif state == "ROTATE":
        print("Rotating clockwise...")
        if rot_counter > 0:
            rot_counter -= 1
            print(f"Rotation in progress... ({3 - rot_counter}/3)")
        elif rot_counter == 0:
            print("Rotation complete.")
            rotation_done = True
        else:
            rotation_done = False

        rot_counter = 3

        if rotation_done:
            print("Rotation complete.")
            obstacle_detected = False
            state = "MOVE_FORWARD"

    elif state == "STOP":
        print("Robot stopped.")
        break

    counter += 1
    time.sleep(1)
