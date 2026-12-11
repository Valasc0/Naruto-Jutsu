Naruto Jutsu

A Python-based computer vision project inspired by Naruto, allowing users to perform hand signs through a webcam and trigger visual effects.

Features

Real-time hand tracking using MediaPipe.

Hand gesture recognition.

Kage Bunshin (Shadow Clone) effect.

Kawarimi (Body Replacement) effect.

Smoke and transformation effects.

Sound effects.

Technologies

Python

OpenCV

MediaPipe Tasks

NumPy

Pygame

Project Structure

Naruto/
├── camera/
├── recognition/
│   ├── handtracker.py
│   ├── gestures.py
│   └── seal_classifier.py
├── Effects/
│   ├── clone.py
│   ├── smoke.py
│   └── kawarimi.py
├── Assets/
│   └── sounds/
├── main.py
├── hand_landmarker.tasks
├── selfie_segmenter.tflite
└── README.md

Installation

Clone the repository:

git clone YOUR_REPOSITORY_URL
cd Naruto

Create a virtual environment:

python3 -m venv venv
source venv/bin/activate

Install dependencies:

pip install opencv-python mediapipe numpy pygame

Download the required MediaPipe models:

Hand Landmarker

Selfie Segmenter

Place both model files in the project root.

Run

python3 main.py

Press Q to exit.

Status

This is an experimental personal project. Gesture recognition and visual effects are still being improved.

Author

Developed as a personal Python and computer vision project.