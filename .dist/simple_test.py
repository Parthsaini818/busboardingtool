"""
Simple Test Script for Beginners
This will check if everything is installed correctly
"""

print("=" * 50)
print("🔍 Checking if everything is installed...")
print("=" * 50)
print()

# Test 1: Check Python
print("1. Testing Python... ", end='')
import sys
print(f"✅ Python {sys.version.split()[0]} found!")

# Test 2: Check NumPy
print("2. Testing NumPy... ", end='')
try:
    import numpy as np
    print(f"✅ NumPy {np.__version__} installed!")
except ImportError:
    print("❌ Not installed! Run: pip install numpy")

# Test 3: Check OpenCV
print("3. Testing OpenCV... ", end='')
try:
    import cv2
    print(f"✅ OpenCV {cv2.__version__} installed!")
except ImportError:
    print("❌ Not installed! Run: pip install opencv-python")

# Test 4: Check DeepFace
print("4. Testing DeepFace... ", end='')
try:
    from deepface import DeepFace
    print("✅ DeepFace installed!")
except ImportError:
    print("❌ Not installed! Run: pip install deepface")

# Test 5: Check Flask
print("5. Testing Flask... ", end='')
try:
    import flask
    print(f"✅ Flask {flask.__version__} installed!")
except ImportError:
    print("❌ Not installed! Run: pip install flask")

# Test 6: Check if webcam works
print("6. Testing Webcam... ", end='')
try:
    import cv2
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        print("✅ Webcam accessible!")
        cap.release()
    else:
        print("⚠️  Webcam not found or permission denied")
except Exception as e:
    print(f"⚠️  Error: {e}")

print()
print("=" * 50)
print("🎉 Setup Check Complete!")
print("=" * 50)
print()
print("✅ If all tests passed, you're ready to start!")
print("❌ If any test failed, install that library and try again")
print()
print("Next step: Run 'python webcam_test.py' to start testing!")