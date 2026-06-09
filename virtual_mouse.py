import cv2
import mediapipe as mp
import pyautogui
import time
from collections import deque

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.75)

screen_w, screen_h = pyautogui.size()
cap = cv2.VideoCapture(0)

prev_x, prev_y = 0, 0
smooth = 6

click_time = 0

# ---------------- GESTURE STABILITY BUFFER ----------------
gesture_buffer = deque(maxlen=5)
stable_gesture = None


def fingers_up(hand):
    tips = [8, 12, 16, 20]
    f = []

    # thumb
    if hand.landmark[4].x < hand.landmark[3].x:
        f.append(1)
    else:
        f.append(0)

    for t in tips:
        if hand.landmark[t].y < hand.landmark[t - 2].y:
            f.append(1)
        else:
            f.append(0)

    return f


def get_gesture(f):
    if f == [0,1,0,0,0]:
        return "MOVE"
    elif f == [1,1,0,0,0]:
        return "CLICK"
    elif f == [0,1,1,0,0]:
        return "DRAG"
    elif f == [0,1,1,1,0]:
        return "SCROLL"
    elif f == [0,0,0,0,0]:
        return "STOP"
    else:
        return "NONE"


while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:

            f = fingers_up(handLms)
            gesture = get_gesture(f)

            # ---------------- STABILITY LOGIC ----------------
            gesture_buffer.append(gesture)

            if gesture_buffer.count(gesture) >= 4:
                stable_gesture = gesture

            index = handLms.landmark[8]
            x = int(index.x * screen_w * 0.8)
            y = int(index.y * screen_h * 0.8)

            prev_x += (x - prev_x) // smooth
            prev_y += (y - prev_y) // smooth

            # ---------------- ACTIONS ONLY IF STABLE ----------------

            if stable_gesture == "MOVE":
                pyautogui.moveTo(prev_x, prev_y)

            elif stable_gesture == "CLICK":
                if time.time() - click_time > 0.4:
                    pyautogui.click()
                    click_time = time.time()

            elif stable_gesture == "DRAG":
                pyautogui.mouseDown()
                pyautogui.moveTo(prev_x, prev_y)

            elif stable_gesture == "SCROLL":
                dy = prev_y - y
                if abs(dy) > 12:
                    pyautogui.scroll(dy // 2)

            elif stable_gesture == "STOP":
                pyautogui.mouseUp()

            cv2.putText(img, f"{stable_gesture}", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255), 2)

    cv2.imshow("Stable AI Mouse", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()