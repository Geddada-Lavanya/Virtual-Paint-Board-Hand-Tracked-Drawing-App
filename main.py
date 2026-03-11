import cv2
import numpy as np
import mediapipe as mp
import os
from datetime import datetime

# ----------------------------
# Mediapipe Setup
# ----------------------------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(static_image_mode=False,
                       max_num_hands=1,
                       min_detection_confidence=0.7,
                       min_tracking_confidence=0.5)

# ----------------------------
# Canvas Setup
# ----------------------------
cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

canvas = np.zeros((720, 1280, 3), np.uint8)
strokes = []  # store strokes for undo

# ----------------------------
# Colors and Brush
# ----------------------------
colors = [(255, 255, 255), (0, 0, 255), (0, 255, 0), (255, 0, 0), (0, 0, 0)]
color_names = ["Pencil", "Red", "Green", "Blue", "Eraser"]
current_color = colors[0]

brush_sizes = [3, 8, 15]  # Small, Medium, Large
brush_index = 0
brush_thickness = brush_sizes[brush_index]

xp, yp = 0, 0

# ----------------------------
# Toolbar
# ----------------------------
def draw_toolbar(frame):
    x = 50
    for i, color in enumerate(colors):
        cv2.rectangle(frame, (x, 20), (x+80, 100), color, cv2.FILLED)
        cv2.putText(frame, color_names[i], (x+2, 115), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)
        x += 120

    cv2.putText(frame, f"Brush Size: {['Small','Medium','Large'][brush_index]}", (550, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

# ----------------------------
# Folder for saved drawings
# ----------------------------
if not os.path.exists("saved_drawings"):
    os.makedirs("saved_drawings")

while True:
    success, frame = cap.read()
    frame = cv2.flip(frame, 1)
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(frame_rgb)

    draw_toolbar(frame)

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            lm_list = []
            h, w, c = frame.shape
            for id, lm in enumerate(handLms.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append((cx, cy))

            if lm_list:
                # Finger tip indexes
                fingers_up = [
                    lm_list[8][1] < lm_list[6][1],   # Index
                    lm_list[12][1] < lm_list[10][1], # Middle
                    lm_list[16][1] < lm_list[14][1], # Ring
                    lm_list[20][1] < lm_list[18][1], # Pinky
                    lm_list[4][0] > lm_list[3][0]    # Thumb (horizontal check)
                ]

                x1, y1 = lm_list[8]  # Index tip

                # ✋ CLEAR CANVAS (if all fingers up)
                if all(fingers_up[:4]):  
                    canvas[:] = 0
                    strokes.clear()
                    cv2.putText(frame, "Canvas Cleared!", (450, 400), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,0,255), 3)
                    xp, yp = 0, 0

                # ✌️ SELECTION MODE
                elif fingers_up[0] and fingers_up[1]:
                    xp, yp = 0, 0
                    if y1 < 120:
                        if 50 < x1 < 130: current_color = colors[0]
                        elif 170 < x1 < 250: current_color = colors[1]
                        elif 290 < x1 < 370: current_color = colors[2]
                        elif 410 < x1 < 490: current_color = colors[3]
                        elif 530 < x1 < 610: current_color = colors[4]

                    cv2.rectangle(frame, (x1-15, y1-15), (x1+15, y1+15), current_color, cv2.FILLED)

                # ☝️ DRAWING MODE
                elif fingers_up[0] and not fingers_up[1]:
                    cv2.circle(frame, (x1, y1), brush_thickness, current_color, cv2.FILLED)
                    if xp == 0 and yp == 0:
                        xp, yp = x1, y1

                    cv2.line(canvas, (xp, yp), (x1, y1), current_color, brush_thickness)
                    strokes.append(((xp, yp), (x1, y1), current_color, brush_thickness))
                    xp, yp = x1, y1
                else:
                    xp, yp = 0, 0

            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

    # Merge canvas with frame
    gray_canvas = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv_canvas = cv2.threshold(gray_canvas, 50, 255, cv2.THRESH_BINARY_INV)
    inv_canvas = cv2.cvtColor(inv_canvas, cv2.COLOR_GRAY2BGR)
    frame = cv2.bitwise_and(frame, inv_canvas)
    frame = cv2.bitwise_or(frame, canvas)

    cv2.putText(frame, "Press 's' to save | 'u' to undo | 'q' to quit | +/- to change size",
                (10, 700), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)
    cv2.imshow("Virtual Paint", frame)

    key = cv2.waitKey(1)
    if key == ord('q'):
        break
    elif key == ord('s'):
        filename = f"saved_drawings/drawing_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        cv2.imwrite(filename, canvas)
        print(f"✅ Saved drawing to {filename}")
    elif key == ord('+'):
        brush_index = min(brush_index + 1, len(brush_sizes)-1)
        brush_thickness = brush_sizes[brush_index]
    elif key == ord('-'):
        brush_index = max(brush_index - 1, 0)
        brush_thickness = brush_sizes[brush_index]
    elif key == ord('u') and strokes:
        strokes.pop()  # remove last stroke
        canvas[:] = 0  # clear canvas
        for stroke in strokes:
            cv2.line(canvas, stroke[0], stroke[1], stroke[2], stroke[3])

cap.release()
cv2.destroyAllWindows()
