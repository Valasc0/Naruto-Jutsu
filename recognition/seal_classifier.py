
import math


class SealClassifier:
    def __init__(self):
        pass

    def isKawarimi(self, landmarks, handedness):
        if "Left" not in landmarks or "Right" not in landmarks:
            return False

        if "Left" not in handedness or "Right" not in handedness:
            return False

        left_landmarks = landmarks["Left"]
        right_landmarks = landmarks["Right"]

        left_fingers = handedness["Left"]
        right_fingers = handedness["Right"]

        left_wrist = left_landmarks[0]
        right_wrist = right_landmarks[0]

        left_mid_finger = left_landmarks[9]
        right_mid_finger = right_landmarks[9]

        wrist_distance = math.dist(
            (left_wrist.x, left_wrist.y),
            (right_wrist.x, right_wrist.y)
        )

        left_hand_size = math.dist(
            (left_wrist.x, left_wrist.y),
            (left_mid_finger.x, left_mid_finger.y)
        )

        right_hand_size = math.dist(
            (right_wrist.x, right_wrist.y),
            (right_mid_finger.x, right_mid_finger.y)
        )

        average_hand_size = (left_hand_size + right_hand_size) / 2

        if average_hand_size == 0:
            return False

        distance_ratio = wrist_distance / average_hand_size

        right_hand_lower = right_wrist.y > left_wrist.y
        hands_close = distance_ratio < 1.5

        correct_fingers = (
            left_fingers == [1, 1, 0, 0, 1] and
            right_fingers == [1, 1, 0, 0, 1]
        )

        return hands_close and right_hand_lower and correct_fingers

    def isKageBunshin(self, landmarks, handedness):
        if "Left" not in landmarks or "Right" not in landmarks:
            return False

        left = landmarks["Left"]
        right = landmarks["Right"]

        def fingers_crossed(hand):
            p1 = hand[6]
            p2 = hand[8]
            p3 = hand[10]
            p4 = hand[12]

            def cross(a, b, c):
                return (
                    (b.x - a.x) * (c.y - a.y)
                    - (b.y - a.y) * (c.x - a.x)
                )

            d1 = cross(p1, p2, p3)
            d2 = cross(p1, p2, p4)
            d3 = cross(p3, p4, p1)
            d4 = cross(p3, p4, p2)

            return d1 * d2 < 0 and d3 * d4 < 0

        left_crossed = fingers_crossed(left)
        right_crossed = fingers_crossed(right)

        wrist_distance = math.dist(
            (left[0].x, left[0].y),
            (right[0].x, right[0].y)
        )

        left_size = math.dist(
            (left[0].x, left[0].y),
            (left[9].x, left[9].y)
        )

        right_size = math.dist(
            (right[0].x, right[0].y),
            (right[9].x, right[9].y)
        )

        average_size = (left_size + right_size) / 2

        if average_size == 0:
            return False

        hands_close = wrist_distance / average_size < 2.0

        return left_crossed and right_crossed and hands_close
