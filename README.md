# 🖱️ AI Virtual Mouse using Hand Gestures

## 📌 Overview
This project is a real-time AI-powered virtual mouse system that enables touchless control of a computer using hand gestures captured through a webcam. It uses computer vision and hand tracking to convert finger movements into mouse actions.

This project demonstrates real-time human-computer interaction using AI-based hand landmark detection.

---

## 🚀 Key Features

- ☝️ Move mouse cursor using index finger
- 🤏 Left click using thumb + index finger pinch
- ✌️ Drag and drop using index + middle fingers
- ☝️☝️☝️ Scroll using three fingers
- ✊ Stop tracking using fist gesture
- Smooth cursor movement using interpolation
- Real-time gesture recognition via webcam

---

## ⚙️ How It Works

- MediaPipe detects 21 hand landmarks in real time
- Finger positions are analyzed to classify gestures
- Each gesture is mapped to a mouse action using PyAutoGUI
- Continuous frame processing enables real-time control

---

## 🛠️ Tech Stack

- Python  
- OpenCV  
- MediaPipe  
- PyAutoGUI  

---

## 📦 Installation

Install dependencies:

pip install opencv-python mediapipe pyautogui

---

## ▶️ Run the Project

python virtual_mouse.py

---

## 🎮 Gesture Controls

☝️ Index finger → Move cursor  
🤏 Thumb + Index → Left click  
✌️ Index + Middle → Drag & Drop  
☝️☝️☝️ Three fingers → Scroll  
✊ Fist → Stop tracking  

---

## 🎯 Project Objective

To build a touchless human-computer interaction system using computer vision and AI-based hand tracking, enabling intuitive control of mouse operations without physical input devices.
 

---

## 👩‍💻 Author

Shruti Verma
Updated for Github achievement.
