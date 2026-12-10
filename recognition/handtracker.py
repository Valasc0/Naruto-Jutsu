import mediapipe as mp
import cv2
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

base_options = python.BaseOptions(model_asset_path='hand_landmarker.tasks' )
options = vision.HandLandmarkerOptions(
    base_options = base_options,
    num_hands = 2
)


class HandTracker():
    def __init__(self):
        self.detector = vision.HandLandmarker.create_from_options(options)
        

    def detect(self,frame):
        rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb_frame)

        result = self.detector.detect(mp_image)
        return result