import cv2
from fer.fer import FER
from pathlib import Path

# Get the folder where face.py is located
BASE_DIR = Path(__file__).resolve().parent

# Load Haar Cascade XML file
cascade_path = BASE_DIR / "haarcascade_frontalface_default.xml"

face_cascade = cv2.CascadeClassifier(str(cascade_path))

# Check whether the face detection model loaded
if face_cascade.empty():
    raise FileNotFoundError(
        f"Could not load Haar Cascade file: {cascade_path}"
    )

print("Face detection model loaded successfully!")

# Initialize emotion detector
emotion_detector = FER(mtcnn=False)

# Initialize webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Could not open webcam. Check camera connection.")

print("Camera started successfully!")
print("Press Q to exit.")

try:
    while True:

        # Capture webcam frame
        ret, frame = cap.read()

        if not ret:
            print("Could not read camera frame.")
            break

        # Convert frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )

        # Process detected faces
        for (x, y, w, h) in faces:

            # Extract face region
            face_region = frame[y:y+h, x:x+w]

            # Detect emotions
            emotion_results = emotion_detector.detect_emotions(
                face_region
            )

            # Default emotion
            dominant_emotion = "Detecting..."

            if emotion_results:
                emotions = emotion_results[0]["emotions"]

                dominant_emotion = max(
                    emotions,
                    key=emotions.get
                )

            # Draw rectangle around face
            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            # Display emotion
            cv2.putText(
                frame,
                dominant_emotion.capitalize(),
                (x, y-10 if y > 25 else y+20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        # Display webcam output
        cv2.imshow("Facial Emotion Detection", frame)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()
    print("Camera stopped successfully.")