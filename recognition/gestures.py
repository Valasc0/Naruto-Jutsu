

class Gestures():
    def __init__(self):
        self.finger_tips = [8, 12, 16, 20, 4]
        self.finger_pips = [6, 10, 14, 18, 3]

    def getFingers(self,hand_landmarks,handedness):        
        self.fingers = []

        for i in range(5):
            finger_tip = self.finger_tips[i]
            finger_pip = self.finger_pips[i]

            if i != 4:
                self.fingers.append(
                    1 if hand_landmarks[finger_tip].y < hand_landmarks[finger_pip].y else 0 
                )    
            else:
                tip_x = hand_landmarks[finger_tip].x
                pip_x = hand_landmarks[finger_pip].x

                if handedness == "Left":
                    self.fingers.append(0 if tip_x >pip_x else 1)
                elif handedness =="Right":
                    self.fingers.append(0 if tip_x <pip_x else 1)
                else:
                    self.fingers.append(0)

  
        return self.fingers

            