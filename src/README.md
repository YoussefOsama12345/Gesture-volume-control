# Source Code Documentation

This directory contains the core modules of the Hand Gesture Recognition System. Each module is designed with a specific responsibility and can be used independently or as part of the complete system.

## 📁 Module Overview

```
src/
├── __init__.py           # Package initialization
├── camera.py            # Camera interface and frame capture
├── hand_detector.py     # Hand detection using MediaPipe
├── gesture_classifier.py # Gesture recognition logic
├── volume_control.py    # System volume control interface
├── config.py            # Configuration settings
└── utils.py             # Utility functions
```

## 🔧 Core Modules

### 1. Camera Module (`camera.py`)

Handles webcam initialization and frame capture with configurable settings.

**Key Features:**
- Configurable camera ID, width, and height
- Simple frame capture interface
- Proper resource cleanup

**Usage Example:**
```python
from src.camera import Camera

# Initialize camera with default settings
camera = Camera()

# Get a frame
frame = camera.get_frame()
if frame is not None:
    # Process the frame
    pass

# Clean up resources
camera.release()
```

**Configuration:**
- `CAMERA_ID`: Camera device ID (default: 0)
- `FRAME_WIDTH`: Frame width in pixels (default: 640)
- `FRAME_HEIGHT`: Frame height in pixels (default: 480)

### 2. Hand Detector Module (`hand_detector.py`)

Uses MediaPipe for real-time hand landmark detection and visualization.

**Key Features:**
- Real-time hand landmark detection
- Configurable detection and tracking confidence
- Hand skeleton visualization
- Support for multiple hands

**Usage Example:**
```python
from src.hand_detector import HandDetector
import cv2

# Initialize hand detector
detector = HandDetector(
    max_hands=1,
    detection_confidence=0.7,
    tracking_confidence=0.7
)

# Process frame and detect hands
frame = detector.find_hands(frame, draw=True)

# Get hand landmarks
landmarks = detector.get_landmarks(frame, hand_num=0)
if landmarks:
    # Process landmarks
    for id, x, y in landmarks:
        print(f"Landmark {id}: ({x}, {y})")
```

**Landmark Structure:**
MediaPipe detects 21 hand landmarks:
- **Landmarks 0-4**: Thumb
- **Landmarks 5-8**: Index finger
- **Landmarks 9-12**: Middle finger
- **Landmarks 13-16**: Ring finger
- **Landmarks 17-20**: Pinky

### 3. Gesture Classifier Module (`gesture_classifier.py`)

Analyzes hand landmarks to classify gestures.

**Key Features:**
- Simple gesture classification logic
- Extensible design for new gestures
- Real-time gesture recognition

**Supported Gestures:**
- **Index Finger Up**: Landmark 8 (fingertip) above landmark 6 (joint)
- **Fist**: All fingers closed (default when index finger is down)

**Usage Example:**
```python
from src.gesture_classifier import GestureClassifier

# Initialize classifier
classifier = GestureClassifier()

# Classify gesture from landmarks
gesture = classifier.classify(landmarks)
print(f"Detected gesture: {gesture}")
```

**Adding New Gestures:**
```python
def classify(self, landmarks):
    if not landmarks:
        return "No Hand"
    
    # Add your gesture logic here
    # Example: Detect thumbs up
    _, x4, y4 = landmarks[4]  # Thumb tip
    _, x3, y3 = landmarks[3]  # Thumb IP joint
    
    if y4 < y3:
        return "Thumbs Up"
    # ... other gestures
```

### 4. Volume Control Module (`volume_control.py`)

Interfaces with Windows audio system for volume control.

**Key Features:**
- Windows audio system integration
- Volume range mapping (0-100%)
- Real-time volume control

**Requirements:**
- Windows OS
- `pycaw` library installed

**Usage Example:**
```python
from src.volume_control import VolumeControl

# Initialize volume control
volume_control = VolumeControl()

# Get current volume
current_volume = volume_control.get_volume()
print(f"Current volume: {current_volume}%")

# Set volume to 50%
volume_control.set_volume(50)
```

**Note:** This module is Windows-specific. For cross-platform support, additional implementations would be needed for macOS and Linux.

### 5. Configuration Module (`config.py`)

Centralized configuration settings for the entire system.

**Settings:**
```python
# Camera settings
CAMERA_ID = 0              # Camera device ID
FRAME_WIDTH = 640          # Frame width
FRAME_HEIGHT = 480         # Frame height

# Hand detection settings
MAX_NUM_HANDS = 1          # Maximum hands to detect
DETECTION_CONFIDENCE = 0.7 # Detection confidence threshold
TRACKING_CONFIDENCE = 0.7  # Tracking confidence threshold

# Distance settings
MIN_DISTANCE = 30          # Minimum hand distance (cm)
MAX_DISTANCE = 200         # Maximum hand distance (cm)
```

**Usage:**
```python
from src.config import CAMERA_ID, FRAME_WIDTH, FRAME_HEIGHT

# Use configuration values
camera = Camera(CAMERA_ID, FRAME_WIDTH, FRAME_HEIGHT)
```

### 6. Utilities Module (`utils.py`)

Helper functions for common operations.

**Functions:**
- `draw_volume_bar()`: Draws a visual volume indicator on frames

**Usage Example:**
```python
from src.utils import draw_volume_bar

# Draw volume bar on frame
draw_volume_bar(
    img=frame,
    vol_percent=75,
    pos=(50, 150),
    size=(30, 200),
    color=(0, 255, 0),
    bg_color=(50, 50, 50)
)
```

## 🔄 Module Integration

### Complete Workflow Example

```python
from src.camera import Camera
from src.hand_detector import HandDetector
from src.gesture_classifier import GestureClassifier
from src.volume_control import VolumeControl
from src.utils import draw_volume_bar

# Initialize all components
camera = Camera()
detector = HandDetector()
classifier = GestureClassifier()
volume_control = VolumeControl()

try:
    while True:
        # Get frame
        frame = camera.get_frame()
        if frame is None:
            break
            
        # Detect hands
        frame = detector.find_hands(frame, draw=True)
        landmarks = detector.get_landmarks(frame)
        
        if landmarks:
            # Classify gesture
            gesture = classifier.classify(landmarks)
            
            # Control volume based on gesture
            current_volume = volume_control.get_volume()
            if gesture == "Index Finger Up":
                volume_control.set_volume(min(100, current_volume + 1))
            elif gesture == "Fist":
                volume_control.set_volume(max(0, current_volume - 1))
            
            # Draw volume bar
            draw_volume_bar(frame, current_volume)
        
        # Display frame
        cv2.imshow("Hand Gesture Recognition", frame)
        
        if cv2.waitKey(1) & 0xFF == 27:  # ESC key
            break
            
finally:
    camera.release()
```

## 🛠️ Development Guidelines

### Adding New Modules

1. **Create the module file** in the `src/` directory
2. **Follow naming conventions**: Use snake_case for files and functions
3. **Add proper documentation**: Include docstrings and comments
4. **Update this README**: Document the new module's functionality
5. **Add to `__init__.py`**: Import the module for easy access

### Module Dependencies

```
camera.py          → config.py
hand_detector.py   → config.py
gesture_classifier.py → (no dependencies)
volume_control.py  → (external: pycaw, comtypes)
utils.py           → (no dependencies)
config.py          → (no dependencies)
```

### Testing Modules

Each module can be tested independently:

```python
# Test camera module
python -c "from src.camera import Camera; c = Camera(); print('Camera OK')"

# Test hand detector
python -c "from src.hand_detector import HandDetector; h = HandDetector(); print('Hand Detector OK')"

# Test gesture classifier
python -c "from src.gesture_classifier import GestureClassifier; g = GestureClassifier(); print('Gesture Classifier OK')"
```

## 🔧 Troubleshooting

### Common Issues

1. **Camera not found**: Check `CAMERA_ID` in `config.py`
2. **Poor hand detection**: Adjust confidence thresholds in `config.py`
3. **Volume control not working**: Ensure `pycaw` is installed and running on Windows
4. **Performance issues**: Reduce frame resolution or increase confidence thresholds

### Performance Optimization

- **Lower resolution**: Reduce `FRAME_WIDTH` and `FRAME_HEIGHT`
- **Higher confidence**: Increase `DETECTION_CONFIDENCE` and `TRACKING_CONFIDENCE`
- **Single hand**: Set `MAX_NUM_HANDS = 1` for better performance

## 📚 Further Reading

- [MediaPipe Hands Documentation](https://google.github.io/mediapipe/solutions/hands)
- [OpenCV Python Documentation](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)
- [pycaw Documentation](https://github.com/AndreMiras/pycaw)

---

**Note**: This source code is designed to be modular and extensible. Each module can be used independently or as part of the complete hand gesture recognition system.
