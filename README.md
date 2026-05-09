# Virtual Mouse using Hand Gestures

A Python application that uses computer vision to control your mouse cursor with hand gestures. This project leverages MediaPipe for hand tracking and PyAutoGUI for mouse control, allowing you to interact with your computer using just your webcam.

## ✨ Features

- **Cursor Control**: Move the cursor using your index finger.
- **Left Click**: Pinch your index finger and thumb together.
- **Drag & Drop**: Pinch and hold to drag items.
- **Scrolling**: Show two fingers (index and middle) and move them up/down.
- **Screenshot**: Raise all four fingers to take a screenshot.

## 🛠️ Prerequisites

- Python 3.6+
- Webcam
- pip (Python package manager)

## 🚀 Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd vir
   ```

2. Install the required packages:
   ```bash
   pip install opencv-python mediapipe pyautogui numpy
   ```

## 🖱️ Usage

1. Make sure your webcam is connected and working
2. Run the application:
   ```bash
   python vir.py
   ```
3. Position your hand in front of the camera:
   - **Move cursor**: Point with your index finger
   - **Left click**: Touch thumb and index finger together
   - **Drag & Drop**: Pinch and hold with thumb and index finger
   - **Scroll**: Show index and middle finger, then move up/down
   - **Screenshot**: Raise all four fingers
4. Press `ESC` to exit the application

## 🎯 Gesture Guide

- 👆 **One finger**: Move cursor
- 🤏 **Pinch**: Left click
- 🤏 **Pinch and hold**: Drag
- ✌️ **Two fingers**: Scroll
- 🖐️ **Four fingers**: Take screenshot

## ⚠️ Notes

- Works best with good lighting conditions
- Keep your hand within the camera frame
- Make sure your hand is well-lit and visible to the camera
- For best results, use a plain background

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
