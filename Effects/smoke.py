
import cv2
import numpy as np
import math


class Smoke:
    def __init__(self):
        self.duration = 0.9
        self.start_time = None
        self.active = False

        self.particles = [
            (0.00, -0.30, 0.30),
            (-0.25, -0.20, 0.35),
            (0.25, -0.20, 0.35),
            (-0.40, 0.05, 0.28),
            (0.40, 0.05, 0.28),
            (-0.20, 0.25, 0.32),
            (0.20, 0.25, 0.32),
            (0.00, 0.10, 0.40),
        ]

    def start(self):
        self.start_time = None
        self.active = True

    def draw(self, frame, center):
        if not self.active:
            return frame

        if self.start_time is None:
            self.start_time = cv2.getTickCount() / cv2.getTickFrequency()

        current_time = cv2.getTickCount() / cv2.getTickFrequency()
        elapsed = current_time - self.start_time
        progress = elapsed / self.duration

        if progress >= 1:
            self.active = False
            return frame

        height, width = frame.shape[:2]
        cx, cy = center

        # Patlama büyümesi ve kaybolma
        scale = 1 + progress * 2
        fade = 1 - progress

        overlay = frame.copy()

        for px, py, radius in self.particles:
            x = int(cx + px * 130 * scale)
            y = int(cy + py * 130 * scale)
            r = int(radius * 100 * scale)

            if r <= 0:
                continue

            # Siyah toon konturu
            cv2.circle(overlay, (x, y), r + 5, (55, 55, 55), -1, cv2.LINE_AA)

            # Beyaz duman
            cv2.circle(overlay, (x, y), r, (245, 245, 245), -1, cv2.LINE_AA)

            # Gri gölge
            cv2.ellipse(
                overlay,
                (x, y + r // 3),
                (r // 2, r // 4),
                0, 0, 180,
                (190, 190, 190),
                -1,
                cv2.LINE_AA
            )

        alpha = max(0, min(1, fade * 1.5))
        frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)

        return frame
