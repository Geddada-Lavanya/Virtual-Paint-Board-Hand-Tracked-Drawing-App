🎨 Virtual Paint Board (Hand-Tracked Drawing App)

Turn your webcam into a virtual drawing canvas!
Control the brush using your index finger and draw directly in the air — no mouse or tablet needed.

🎮 Features

🖐️ Hand Gesture Control

Use your index finger as a paintbrush.

Raise index + middle finger together → select color/tool.

Only raise index finger → draw.

🎨 Multiple Colors & Tools

Choose between Red, Green, Blue, Eraser, and Clear Canvas.

Color selection shown as a toolbar at the top of the screen.

🖌️ Dynamic Brush Size

Brush thickness can be adjusted (small, medium, large).

🗑️ Clear & Undo

Clear the entire screen with a gesture.

(Optional) Undo last stroke.

💾 Save Drawing

Press s key to save the canvas as an image (e.g., drawing.png).

📸 Live Webcam Feed

Real-time video feed with the drawing overlaid on top.

🧰 Tech Stack

Python

OpenCV – For webcam input, image display, and drawing operations.

MediaPipe – For accurate hand & finger tracking.

NumPy – For managing drawing canvas as an array.

🚀 Getting Started
✅ Prerequisites

Install dependencies:

pip install opencv-python mediapipe numpy

📂 Project Structure
VirtualPaint/
 ├── main.py
 ├── saved_drawings/  (created automatically when saving)

▶️ How to Run
python main.py


💡 Usage Tips:

Two Fingers Up → Select tool/color from top bar.

One Finger Up → Draw.

Five Fingers Up → Clear canvas.

Keyboard Shortcuts:

+ / - → Change brush size

u → Undo last stroke

s → Save

q → Quit

💡 Highlights

✅ Contactless Drawing – No mouse or stylus needed, just your hand.
✅ Color Toolbar – Intuitive on-screen color picker.
✅ Eraser Mode – Erase mistakes by switching to eraser tool.
✅ Persistent Canvas – Drawings remain until cleared manually.
✅ Minimal UI – Focus entirely on creativity.