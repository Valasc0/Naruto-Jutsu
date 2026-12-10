
import cv2
import numpy as np
import time
import math


class Kawarimi:
    def __init__(self):
        self.active = False
        self.start_time = None

        self.duration = 3.0

        self.background = None
        self.center = None

        self.body_width = 0
        self.body_height = 0

    def start(self, frame, mask):

        height, width = frame.shape[:2]

        mask = (mask > 0).astype(np.uint8) * 255

        kernel = np.ones((15, 15), np.uint8)
        mask = cv2.dilate(mask, kernel, iterations=2)

        points = cv2.findNonZero(mask)

        if points is None:
            return

        x, y, w, h = cv2.boundingRect(points)

        self.center = (x + w // 2, y + h // 2)

        self.body_width = w
        self.body_height = h

        self.background = cv2.inpaint(
            frame,
            mask,
            15,
            cv2.INPAINT_TELEA
        )

        self.start_time = time.time()
        self.active = True

    def drawLog(self, frame, center, angle=0):

        cx, cy = center

        log_width = max(100, int(self.body_width * 0.75))
        log_height = max(35, int(self.body_height * 0.18))

        # Odunu ayrı görüntüde çiz
        log = np.zeros(
            (log_height + 20, log_width + 20, 4),
            dtype=np.uint8
        )

        lx = 10
        ly = 10

        # Odun gövdesi
        cv2.rectangle(
            log,
            (lx + 12, ly),
            (lx + log_width - 12, ly + log_height),
            (55, 105, 165, 255),
            -1
        )

        # Odun gövdesi üst gölgesi
        cv2.rectangle(
            log,
            (lx + 12, ly),
            (lx + log_width - 12, ly + log_height // 4),
            (35, 70, 120, 255),
            -1
        )

        # Dış kontur
        cv2.rectangle(
            log,
            (lx + 12, ly),
            (lx + log_width - 12, ly + log_height),
            (25, 25, 25, 255),
            3
        )

        # Kesilmiş ağaç uçları
        for x in (lx + 12, lx + log_width - 12):

            cv2.ellipse(
                log,
                (x, ly + log_height // 2),
                (12, log_height // 2),
                0, 0, 360,
                (110, 155, 195, 255),
                -1
            )

            cv2.ellipse(
                log,
                (x, ly + log_height // 2),
                (7, log_height // 3),
                0, 0, 360,
                (40, 75, 115, 255),
                2
            )

        # Ağaç damarları
        for i in range(1, 5):

            line_x = lx + i * log_width // 5

            cv2.line(
                log,
                (line_x, ly + 4),
                (line_x - 5, ly + log_height - 4),
                (35, 65, 110, 255),
                2
            )

        # Döndürme
        matrix = cv2.getRotationMatrix2D(
            (log.shape[1] // 2, log.shape[0] // 2),
            angle,
            1
        )

        rotated = cv2.warpAffine(
            log,
            matrix,
            (log.shape[1], log.shape[0]),
            flags=cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_CONSTANT,
            borderValue=(0, 0, 0, 0)
        )

        # Ekrana yerleştir
        rh, rw = rotated.shape[:2]

        x1 = int(cx - rw // 2)
        y1 = int(cy - rh // 2)

        x2 = x1 + rw
        y2 = y1 + rh

        # Ekran sınırlarını kontrol et
        fx1 = max(0, x1)
        fy1 = max(0, y1)
        fx2 = min(frame.shape[1], x2)
        fy2 = min(frame.shape[0], y2)

        if fx1 >= fx2 or fy1 >= fy2:
            return frame

        crop = rotated[
            fy1 - y1:fy2 - y1,
            fx1 - x1:fx2 - x1
        ]

        alpha = crop[:, :, 3:4] / 255.0

        background = frame[fy1:fy2, fx1:fx2]

        foreground = crop[:, :, :3]

        frame[fy1:fy2, fx1:fx2] = (
            foreground * alpha +
            background * (1 - alpha)
        ).astype(np.uint8)

        return frame

    def update(self, smoke_effect):

        if not self.active:
            return None

        elapsed = time.time() - self.start_time

        if elapsed >= self.duration:
            self.active = False
            return self.background.copy()

        output = self.background.copy()

        cx, cy = self.center

        # AŞAMA 1: Duman patlaması
        if elapsed < 0.7:

            output = smoke_effect.draw(
                output,
                self.center
            )

        # AŞAMA 2: Odun düşüşü
        elif elapsed < 1.5:

            fall_progress = (elapsed - 0.7) / 0.8

            fall_distance = int(
                self.body_height * 0.8 * fall_progress
            )

            fall_y = cy + fall_distance

            angle = math.sin(fall_progress * math.pi) * 25

            output = self.drawLog(
                output,
                (cx, fall_y),
                angle
            )

        # AŞAMA 3: Odun yerde kalır
        else:

            output = self.drawLog(
                output,
                (cx, cy + int(self.body_height * 0.8)),
                0
            )

        return output
