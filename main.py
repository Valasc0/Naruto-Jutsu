
from camera import camera
import cv2
import pygame
import time

from recognition import handtracker, gestures, seal_classifier
from Effects import clone, smoke, kawarimi


# -------------------------
# NESNELER
# -------------------------

ht = handtracker.HandTracker()
cam = camera.Camera()

gest = gestures.Gestures()
seal = seal_classifier.SealClassifier()

kage = clone.Clone()

# İki efektin dumanı birbirinden bağımsız
kage_smoke = smoke.Smoke()
kawarimi_smoke = smoke.Smoke()

kawarimi_effect = kawarimi.Kawarimi()


# -------------------------
# ZAMANLAYICILAR
# -------------------------

kage_start = None
kage_smoke_active = False
kage_smoke_frame = None

kawarimi_start = None


# -------------------------
# SESLER
# -------------------------

pygame.mixer.init()

kage_sound = pygame.mixer.Sound("Assets/sounds/kage.wav")
smoke_sound = pygame.mixer.Sound("Assets/sounds/smoke.wav")


# -------------------------
# ANA DÖNGÜ
# -------------------------

while True:

    ret, frame = cam.Read()

    if not ret or frame is None:
        break

    result = ht.detect(frame=frame)


    # -------------------------
    # EL TANIMA
    # -------------------------

    hands = {}
    landmarks = {}

    for i, hand_landmarks in enumerate(result.hand_landmarks):

        handedness = result.handedness[i][0].category_name

        fingers = gest.getFingers(
            hand_landmarks,
            handedness
        )

        hands[handedness] = fingers
        landmarks[handedness] = hand_landmarks


    # -------------------------
    # JUTSU ALGILAMA
    # -------------------------

    if len(landmarks) == 2:

        if seal.isKawarimi(landmarks, hands):

            if kawarimi_start is None and not kawarimi_effect.active:

                mask = kage.getMask(frame)

                kawarimi_effect.start(
                    frame,
                    mask
                )

                if kawarimi_effect.active:

                    kawarimi_start = time.time()

                    kawarimi_smoke.start()
                    smoke_sound.play()


        elif seal.isKageBunshin(landmarks, hands):

            if kage_start is None and not kage_smoke_active:

                kage_sound.play()

                kage_start = time.time()


    # -------------------------
    # KAGE BUNSHIN
    # -------------------------

    if kage_start is not None:

        elapsed = time.time() - kage_start

        if elapsed < 2:
            pass

        elif elapsed < 10:

            person = kage.extractPerson(frame)

            clone_frame = kage.createClone(
                frame,
                person
            )

            cv2.imshow(
                "Kage Bunshin",
                clone_frame
            )

        else:

            kage_smoke_frame = clone_frame.copy()

            kage_smoke.start()

            smoke_sound.play()

            kage_smoke_active = True

            kage_start = None


    # -------------------------
    # KAGE BUNSHIN DUMAN
    # -------------------------

    if kage_smoke_active:

        height, width = kage_smoke_frame.shape[:2]

        smoke_center = (
            width * 3 // 4,
            height // 2
        )

        kage_smoke_frame = kage_smoke.draw(
            kage_smoke_frame,
            smoke_center
        )

        cv2.imshow(
            "Kage Bunshin",
            kage_smoke_frame
        )

        if not kage_smoke.active:

            kage_smoke_active = False
            kage_smoke_frame = None

            cv2.destroyWindow("Kage Bunshin")


    # -------------------------
    # KAWARIMI
    # -------------------------

    if kawarimi_effect.active:

        kawarimi_frame = kawarimi_effect.update(
            kawarimi_smoke
        )

        if kawarimi_frame is not None:

            frame = kawarimi_frame

        else:

            kawarimi_start = None


    # -------------------------
    # KAMERA
    # -------------------------

    cv2.imshow(
        "Cam vision",
        frame
    )


    # -------------------------
    # ÇIKIŞ
    # -------------------------

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# -------------------------
# TEMİZLİK
# -------------------------

cam.Release()
kage.close()
pygame.mixer.quit()
