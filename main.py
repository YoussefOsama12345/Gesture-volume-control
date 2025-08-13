from src.camera import Camera
from src.hand_detector import HandDetector
from src.volume_control import VolumeControl
from src.gesture_classifier import GestureClassifier
from src.config import *
import cv2

def main():
    try:
        cam = Camera(
            camera_id=CAMERA_ID, 
            width=FRAME_WIDTH,
            height=FRAME_HEIGHT
        )
        
        if not cam.cap.isOpened():
            print("Error: Could not open camera!")
            return

        detector = HandDetector(
            max_hands=MAX_NUM_HANDS,
            detection_confidence=DETECTION_CONFIDENCE,
            tracking_confidence=TRACKING_CONFIDENCE
        )

        classifier = GestureClassifier()
        vol_ctrl = VolumeControl()
        
        print("Hand Gesture Recognition Started!")
        print("Show your hand to the camera:")
        print("- Index finger up: Increase volume")
        print("- Fist: Decrease volume")
        print("- Press ESC to exit")
        
    except Exception as e:
        print(f"Error initializing: {e}")
        return

    while True:
        frame = cam.get_frame()
        if frame is None:
            print("Error: Could not read frame from camera!")
            break

        frame = detector.find_hands(frame)
        landmarks = detector.get_landmarks(frame)

        if landmarks:
            gesture = classifier.classify(landmarks)
            current_vol = vol_ctrl.get_volume()
            
            if gesture == "Index Finger Up":
                new_vol = min(100, current_vol + 1)
                vol_ctrl.set_volume(new_vol)
                print(f"Volume: {new_vol:.1f}%")
            elif gesture == "Fist":
                new_vol = max(0, current_vol - 1)
                vol_ctrl.set_volume(new_vol)
                print(f"Volume: {new_vol:.1f}%")

        cv2.imshow("Gesture Volume Control", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()
    cv2.destroyAllWindows()
        
    
        
if __name__ == "__main__":
    main()

