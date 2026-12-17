# Emotion Detection Using Python

## Project Overview

Face and Emotion Detection is a Python-based computer vision application that detects human faces and identifies facial emotions in real time using a webcam.

The system uses OpenCV for face detection and the FER (Facial Emotion Recognition) library to recognize emotions from facial expressions.

## Features

- Real-time face detection using a webcam.
- Facial emotion recognition.
- Displays detected faces with rectangular bounding boxes.
- Identifies emotions such as Happy, Sad, Angry, Neutral, and Surprise.
- Live visual feedback.
- Simple and user-friendly interface.

## Technologies Used

- Python
- OpenCV
- FER (Facial Emotion Recognition)
- Haar Cascade Classifier
- Computer Vision

## Project Structure

```text
cg/
│
├── 1.py
│
└── Face_detection/
    ├── face.py
    └── haarcascade_frontalface_default.xml
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd cg/Face_detection
```

### 3. Install Required Libraries

```bash
python -m pip install opencv-python
python -m pip install fer
python -m pip install "setuptools<81"
```

### 4. Run the Application

```bash
python face.py
```

## How It Works

1. The application accesses the webcam.
2. OpenCV captures live video frames.
3. Haar Cascade detects faces in each frame.
4. The FER library analyzes facial expressions.
5. The dominant emotion is displayed on the screen.

## Requirements

- Python installed on your computer.
- Working webcam.
- Internet connection for installing dependencies.
- Required Python libraries.

## Controls

Press **Q** to close the webcam window and exit the application.

## Future Enhancements

- Improve emotion recognition accuracy.
- Add emotion detection history.
- Develop a graphical dashboard.
- Store detected emotions in a database.
- Support multiple face detection.

## Author

Developed as a Python Computer Vision Project.

---

**Note:** Emotion recognition is an estimate based on facial expressions and should not be treated as a reliable measure of a person's actual emotional state.
