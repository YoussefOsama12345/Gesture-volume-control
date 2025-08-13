# Contributing to Hand Gesture Recognition System

Thank you for your interest in contributing to the Hand Gesture Recognition System! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

We welcome contributions from the community! Here are the main ways you can contribute:

- 🐛 **Bug Reports**: Report issues you encounter
- 💡 **Feature Requests**: Suggest new features or improvements
- 🔧 **Code Contributions**: Submit pull requests with code changes
- 📚 **Documentation**: Improve or add documentation
- 🧪 **Testing**: Help test the application and report findings

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher
- Git
- A webcam for testing
- Windows OS (for volume control functionality)

### Development Setup

1. **Fork the Repository**
   ```bash
   # Fork on GitHub, then clone your fork
   git clone https://github.com/YOUR_USERNAME/hand_gesture.git
   cd hand_gesture
   ```

2. **Create a Virtual Environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set Up Pre-commit Hooks** (Optional but Recommended)
   ```bash
   pip install pre-commit
   pre-commit install
   ```

## 📝 Code Style Guidelines

### Python Code Style

We follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guidelines:

- **Indentation**: 4 spaces (no tabs)
- **Line Length**: Maximum 88 characters (Black formatter)
- **Naming Conventions**:
  - Variables and functions: `snake_case`
  - Classes: `PascalCase`
  - Constants: `UPPER_SNAKE_CASE`
- **Imports**: Group imports in this order:
  1. Standard library imports
  2. Third-party imports
  3. Local application imports

### Example Code Style

```python
# Good
import os
import sys
from typing import List, Optional

import cv2
import mediapipe as mp
import numpy as np

from src.config import CAMERA_ID, FRAME_WIDTH
from src.utils import calculate_distance


class HandGestureDetector:
    """Detects hand gestures using MediaPipe."""
    
    def __init__(self, confidence: float = 0.7) -> None:
        self.confidence = confidence
        self.mp_hands = mp.solutions.hands
        
    def detect_gesture(self, landmarks: List) -> Optional[str]:
        """Detect gesture from hand landmarks."""
        if not landmarks:
            return None
            
        # Process landmarks and return gesture type
        return self._classify_gesture(landmarks)
```

### Documentation

- **Docstrings**: Use Google-style docstrings for all public functions and classes
- **Comments**: Add comments for complex logic
- **README Updates**: Update documentation when adding new features

## 🧪 Testing Guidelines

### Running Tests

Before submitting a pull request, ensure your code works correctly:

1. **Basic Functionality Test**
   ```bash
   python main.py
   ```
   - Verify the application starts without errors
   - Test hand detection with your webcam
   - Verify volume control gestures work

2. **Code Quality Checks**
   ```bash
   # Install development dependencies
   pip install black flake8 mypy
   
   # Format code
   black src/ main.py
   
   # Lint code
   flake8 src/ main.py
   
   # Type checking (if applicable)
   mypy src/ main.py
   ```

### Test Scenarios

When contributing, test these scenarios:

- [ ] Application starts without errors
- [ ] Hand detection works in different lighting conditions
- [ ] Gesture recognition is accurate
- [ ] Volume control responds correctly
- [ ] Application exits cleanly with ESC key
- [ ] No memory leaks during extended use

## 🔄 Contribution Workflow

### 1. Create an Issue

Before making significant changes, create an issue to discuss:
- Bug reports with detailed steps to reproduce
- Feature requests with use cases
- Enhancement proposals

### 2. Create a Feature Branch

```bash
# Create and switch to a new branch
git checkout -b feature/your-feature-name

# Or for bug fixes
git checkout -b fix/your-bug-description
```

### 3. Make Your Changes

- Write clear, well-documented code
- Follow the code style guidelines
- Add tests if applicable
- Update documentation as needed

### 4. Commit Your Changes

```bash
# Stage your changes
git add .

# Commit with a descriptive message
git commit -m "feat: add new gesture recognition for thumbs up

- Implement thumbs up gesture detection
- Add corresponding volume control action
- Update documentation with new gesture
- Add tests for new functionality"
```

### 5. Push and Create Pull Request

```bash
# Push to your fork
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub with:
- Clear description of changes
- Reference to related issues
- Screenshots/videos for UI changes
- Test results

## 📋 Pull Request Guidelines

### Before Submitting

- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] No new warnings or errors
- [ ] Changes are focused and atomic

### Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Code refactoring
- [ ] Performance improvement

## Testing
- [ ] Tested on Windows
- [ ] Tested with webcam
- [ ] Verified gesture recognition
- [ ] Checked volume control

## Screenshots/Videos
Add screenshots or videos if applicable

## Checklist
- [ ] My code follows the style guidelines
- [ ] I have performed a self-review
- [ ] I have commented my code where necessary
- [ ] I have made corresponding changes to documentation
- [ ] My changes generate no new warnings
```

## 🏗️ Project Structure

Understanding the project structure helps with contributions:

```
hand_gesture/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── CONTRIBUTING.md         # This file
├── README.md              # Project documentation
├── LICENSE                # MIT License
├── src/
│   ├── __init__.py        # Package initialization
│   ├── camera.py          # Camera interface and frame capture
│   ├── hand_detector.py   # Hand detection using MediaPipe
│   ├── gesture_classifier.py # Gesture recognition logic
│   ├── volume_control.py  # System volume control interface
│   ├── config.py          # Configuration settings
│   └── utils.py           # Utility functions
```

## 🎯 Areas for Contribution

### High Priority
- [ ] Add more gesture recognition (thumbs up, peace sign, etc.)
- [ ] Improve gesture detection accuracy
- [ ] Add cross-platform volume control support
- [ ] Implement gesture recording and custom training
- [ ] Add GUI interface

### Medium Priority
- [ ] Performance optimizations
- [ ] Better error handling and logging
- [ ] Configuration file support
- [ ] Unit tests and integration tests
- [ ] CI/CD pipeline setup

### Low Priority
- [ ] Documentation improvements
- [ ] Code refactoring
- [ ] Performance monitoring
- [ ] Accessibility features

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Environment Information**:
   - Operating System and version
   - Python version
   - Package versions (`pip freeze`)

2. **Steps to Reproduce**:
   - Clear, step-by-step instructions
   - Expected vs actual behavior

3. **Additional Information**:
   - Error messages or logs
   - Screenshots or videos
   - Hardware information (webcam model, etc.)

## 💡 Feature Requests

When requesting features:

1. **Describe the Problem**: What issue does this solve?
2. **Propose a Solution**: How should it work?
3. **Use Cases**: Who would benefit from this?
4. **Implementation Ideas**: Any technical suggestions?

## 📞 Getting Help

- **Issues**: Use GitHub Issues for bugs and feature requests
- **Discussions**: Use GitHub Discussions for questions and ideas
- **Code Review**: All contributions are reviewed by maintainers

## 🏆 Recognition

Contributors will be recognized in:
- Project README
- Release notes
- GitHub contributors page

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to the Hand Gesture Recognition System! 🎉
