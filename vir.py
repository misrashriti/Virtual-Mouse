import cv2
import mediapipe as mp
import pyautogui
import time
import numpy as np

# Disable PyAutoGUI fail-safe
pyautogui.FAILSAFE = False

try:
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise Exception("Could not open webcam")

    # Initialize hand detector
    hand_detector = mp.solutions.hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.5
    )
    drawing_utils = mp.solutions.drawing_utils

    # Get screen size
    screen_width, screen_height = pyautogui.size()
    prev_click_time = 0
    dragging = False

    def get_distance(p1, p2):
        return np.linalg.norm(np.array(p1) - np.array(p2))

    def fingers_up(landmarks):
        finger_tips = [8, 12, 16, 20]  # Index, Middle, Ring, Pinky
        fingers = []
        
        for tip in finger_tips:
            if landmarks[tip].y < landmarks[tip - 2].y:
                fingers.append(1)  # Finger is up
            else:
                fingers.append(0)  # Finger is down
        return fingers

    while True:
        # Read frame from webcam
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture video")
            break

        # Flip and process frame
        frame = cv2.flip(frame, 1)
        frame_height, frame_width, _ = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detect hands
        output = hand_detector.process(rgb_frame)
        hands = output.multi_hand_landmarks

        if hands:
            for hand in hands:
                # Draw hand landmarks
                drawing_utils.draw_landmarks(frame, hand)
                landmarks = hand.landmark

                # Get finger positions
                index_finger = landmarks[8]
                thumb_tip = landmarks[4]
                middle_finger = landmarks[12]

                # Calculate screen positions
                screen_x = np.interp(index_finger.x, [0, 1], [0, screen_width])
                screen_y = np.interp(index_finger.y, [0, 1], [0, screen_height])

                # Move cursor
                pyautogui.moveTo(screen_x, screen_y, duration=0.1)

                # Calculate distance between index and thumb
                click_distance = get_distance(
                    [index_finger.x, index_finger.y],
                    [thumb_tip.x, thumb_tip.y]
                )

                # Click Gesture (Pinch index and thumb)
                if click_distance < 0.03:  # Threshold for pinch detection
                    if time.time() - prev_click_time > 0.5:  # Debounce
                        if not dragging:
                            pyautogui.mouseDown()
                            dragging = True
                            prev_click_time = time.time()
                else:
                    if dragging:
                        pyautogui.mouseUp()
                        dragging = False

                # Scroll Gesture (Index and Middle fingers up)
                fingers = fingers_up(landmarks)
                if fingers[0] == 1 and fingers[1] == 1 and sum(fingers) == 2:
                    if middle_finger.y < index_finger.y:
                        pyautogui.scroll(20)
                    else:
                        pyautogui.scroll(-20)

                # Screenshot Gesture (All fingers up)
                if sum(fingers) == 4:  # All four fingers up
                    if time.time() - prev_click_time > 2:  # 2-second cooldown
                        pyautogui.screenshot("screenshot.png")
                        print("Screenshot Taken")
                        prev_click_time = time.time()

                # Draw circles on key points for visualization
                cv2.circle(frame, (int(index_finger.x * frame_width), int(index_finger.y * frame_height)), 
                          10, (0, 255, 0), -1)  # Green for index
                cv2.circle(frame, (int(thumb_tip.x * frame_width), int(thumb_tip.y * frame_height)), 
                          10, (255, 0, 0), -1)  # Blue for thumb

        # Show the frame
        cv2.imshow('Virtual Mouse', frame)

        # Exit on ESC key
        if cv2.waitKey(1) == 27:
            break

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    # Release resources
    if 'cap' in locals() and cap.isOpened():
        cap.release()
    cv2.destroyAllWindows()