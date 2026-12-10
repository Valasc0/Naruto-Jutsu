import cv2  



class Camera():
    def __init__(self):
        self.cam = cv2.VideoCapture(0)
        self.frameWidth = int(self.cam.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.frameHeight = int(self.cam.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    def Read(self):
        self.ret , self.frame =self.cam.read()
        return self.ret,self.frame

    def Release(self):
        self.cam.release()
        cv2.destroyAllWindows()


     
    
