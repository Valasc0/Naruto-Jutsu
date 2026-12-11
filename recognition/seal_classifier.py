import math

class SealClassifier():
    def __init__(self):
        pass

    def isKawarimi(self,landmarks,handedness):
        if "Left" not in landmarks or "Right" not in landmarks:
            return False
        if "Left" not in handedness or "Right" not in handedness:
            return False

        left_landmarks = landmarks["Left"]
        right_landmarks = landmarks["Right"]

        
        left_fingers=handedness["Left"]
        right_fingers=handedness["Right"]

        leftWrist = left_landmarks[0]
        rightWrist = right_landmarks[0]

        leftMidFinger = left_landmarks[9]
        rightMidFinger = right_landmarks[9]

        
        wrist_distance = math.dist(
            (leftWrist.x, leftWrist.y),
            (rightWrist.x, rightWrist.y)
        )
        
        left_hand_size = math.dist(
            (leftWrist.x, leftWrist.y),
            (leftMidFinger.x, leftMidFinger.y)
        )

        right_hand_size = math.dist(
            (rightWrist.x, rightWrist.y),
            (rightMidFinger.x, rightMidFinger.y)
        )

        average_hand_size = (left_hand_size + right_hand_size) / 2
        
        distance_ratio = wrist_distance / average_hand_size

        right_hand_lower = rightWrist.y > leftWrist.y
        
        hands_close = distance_ratio < 1.5
            
        correct_fingers = (
        left_fingers == [1, 1, 0, 0, 0] and
        right_fingers == [1, 1, 0, 0, 0]
        )

        if hands_close and right_hand_lower and correct_fingers:
            return True

        return False
         

        
        
    def isKageBunshin(self,landmarks,handedness):
        if "Left" not in landmarks or "Right" not in landmarks:
            return False
        if "Left" not in handedness or "Right" not in handedness:
            return False
        
        left_landmarks = landmarks["Left"]
        right_landmarks = landmarks["Right"]
        
                
        left_fingers=handedness["Left"]
        right_fingers=handedness["Right"]
        
        leftWrist = left_landmarks[0]
        rightWrist = right_landmarks[0]
        
        leftMidFinger = left_landmarks[9]
        rightMidFinger = right_landmarks[9]
        
                
        wrist_distance = math.dist(
            (leftWrist.x, leftWrist.y),
            (rightWrist.x, rightWrist.y)
        )
                
        left_hand_size = math.dist(
            (leftWrist.x, leftWrist.y),
            (leftMidFinger.x, leftMidFinger.y)
        )
        
        right_hand_size = math.dist(
            (rightWrist.x, rightWrist.y),
            (rightMidFinger.x, rightMidFinger.y)
        )
        
        average_hand_size = (left_hand_size + right_hand_size) / 2
                
        distance_ratio = wrist_distance / average_hand_size
        
        LeftHandHorizontal = leftWrist.y - leftMidFinger.y < 0.8
        rightHandVertical =  -0.1 < rightWrist.x - rightMidFinger.x < 0.1 
        isPlus = leftWrist.x - rightWrist.x < 0.4 and rightWrist.y -leftWrist.y < 0.3 
        

        print(leftWrist.x - rightWrist.x)
        print(rightWrist.y - leftWrist.y)
        print(isPlus)



        if LeftHandHorizontal and rightHandVertical and isPlus:
            return True

        return False