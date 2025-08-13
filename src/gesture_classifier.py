

class GestureClassifier:
    def __init__(self):
        pass

    def classify(self, landmarks):
        """
        Receives a list of landmarks in the format [(id, x, y), ...]
        and determines the gesture based on the finger positions.
        This is a simple example that distinguishes between
        "Index Finger Up" and "Fist" gestures.
        """

        if not landmarks:
            return "No Hand"


        _, x8, y8 = landmarks[8]
        _, x6, y6 = landmarks[6]

        
        if y8 < y6:
            return "Index Finger Up"
        else:
            return "Fist" 
