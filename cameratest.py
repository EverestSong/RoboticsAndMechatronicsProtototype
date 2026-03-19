# Import the OpenCV library
import cv2


# Setup our webcam, the 0 refers to the first video device (Our USB webcam)

cam = cv2.VideoCapture(0)


while True:

   # Read a frame in from our camera
   check, frame = cam.read()

   frame = cv2.resize(frame, (648, 448))
   frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
   # Show our video frame

   cv2.imshow('video', frame)
   # Break out of the loop if we press the Escape key

   key = cv2.waitKey(1)

   if key == 27:
    break


# Close the video device and close the window

cam.release()
cv2.destroyAllWindows() 