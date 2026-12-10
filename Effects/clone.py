
import mediapipe as mp
import cv2
import numpy as np

from mediapipe.tasks import python
from mediapipe.tasks.python import vision


class Clone():
    def __init__(self):
        base_options = python.BaseOptions(
            model_asset_path="selfie_segmenter.tflite"
        )

        options = vision.ImageSegmenterOptions(
            base_options=base_options,
            output_confidence_masks=True
        )

        self.segmenter = vision.ImageSegmenter.create_from_options(
            options
        )

    def getMask(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        result = self.segmenter.segment(mp_image)

        mask = np.squeeze(result.confidence_masks[0].numpy_view())

        mask = (mask > 0.5).astype(np.uint8) * 255
        
        return mask

    def extractPerson(self, frame):
        mask = self.getMask(frame)

        rgba = cv2.cvtColor(frame, cv2.COLOR_BGR2BGRA)

        rgba[:, :, 3] = mask

        return rgba

    
    def createClone(self, frame, person):
        height, width = frame.shape[:2]

        # Klonun yatay konumu
        clone_x = width // 2

        # Kişiyi sağ tarafa kaydır
        clone_layer = np.zeros_like(person)

        clone_layer[:, clone_x:, :] = person[:, :width - clone_x, :]

        # Alpha ile orijinal görüntü üzerine bindir
        alpha = clone_layer[:, :, 3:4] / 255.0

        result = (
            frame * (1 - alpha) +
            clone_layer[:, :, :3] * alpha
        )

        return result.astype(np.uint8)


    def close(self):
        self.segmenter.close()
