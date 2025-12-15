import time

# Initial state
state = "START"

# Fake sensor inputs
obstacle_detected = False
rotation_done = False
failure = False

while True:
    print(f"\nCURRENT STATE: {state}")

    if state == "START":
        print("Starting robot...")
        state = "MOVE_FORWARD"

    elif state == "MOVE_FORWARD":
        print("Moving forward...")

        # Simulate events
        obstacle_detected = True   # pretend sensor saw obstacle

        if failure:
            print("Failure detected!")
            state = "STOP"
        elif obstacle_detected:
            print("Obstacle detected!")
            state = "ROTATE"

    elif state == "ROTATE":
        print("Rotating 90 degrees clockwise...")

        # Simulate rotation completion
        rotation_done = True

        if rotation_done:
            print("Rotation complete.")
            obstacle_detected = False
            state = "MOVE_FORWARD"

    elif state == "STOP":
        print("Robot stopped.")
        break

    time.sleep(1)
