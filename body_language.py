
import cv2
import mediapipe as mp
import numpy as np

from PIL import Image
from io import BytesIO


def analyze_posture(image_bytes):

    # Convert image bytes into RGB
    image = Image.open(BytesIO(image_bytes)).convert("RGB")

    image_array = np.array(image)

    # Flip image horizontally (mirror effect)
    image_array = cv2.flip(image_array, 1)

    height, width, _ = image_array.shape

    annotated_image = cv2.cvtColor(
        image_array.copy(),
        cv2.COLOR_RGB2BGR
    )

    feedback = []

    # Initialize MediaPipe face detector
    mp_face = mp.solutions.face_detection

    with mp_face.FaceDetection(
        model_selection=0,
        min_detection_confidence=0.5
    ) as face_detector:

        results = face_detector.process(image_array)

        if results.detections:

            for detection in results.detections:

                bbox = detection.location_data.relative_bounding_box

                x = max(0, int(bbox.xmin * width))
                y = max(0, int(bbox.ymin * height))

                box_width = int(bbox.width * width)
                box_height = int(bbox.height * height)

                # Draw rectangle around face
                cv2.rectangle(
                    annotated_image,
                    (x, y),
                    (
                        min(x + box_width, width - 1),
                        min(y + box_height, height - 1)
                    ),
                    (0, 255, 0),
                    3
                )

            feedback.append("Face detected successfully!")

        else:

            feedback.append(
                "No face detected. Please face the camera "
                "and ensure proper lighting."
            )

    annotated_image = cv2.cvtColor(
        annotated_image,
        cv2.COLOR_BGR2RGB
    )

    return annotated_image, feedback
