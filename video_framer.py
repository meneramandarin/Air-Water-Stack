import cv2
import time

class video_framer(object):
    def __init__(self, path):                       # takes path
        self.video_capture = cv2.VideoCapture()     # video capture object takes videos from places
        self.path = path                            # file name/ file location
        self.old_time = time.time()                 # frame counter, takes time function started

    def get_video_frame(self):
        success, frame = self.video_capture.read()  # return values, either true or false
        if success:
            return frame                            # true, shows frame, works
        if not self.video_capture.isOpened():       # false, gives path
            self.video_capture.open(self.path)

        else:
            self.video_capture.set(cv2.cv.CV_CAP_PROP_POS_FRAMES, 0)  # reached end of stream, go back to 0

        frame = self.video_capture.read()[1]        #if success returns frame, if not opens file and tries again to give frame
        return frame
