# Hand‑Pinch Detector

A minimal Python script using **OpenCV** and **MediaPipe** to detect pinch gestures in real time.

---

## Requirements

```bash
pip install opencv-python mediapipe
```

---

## Usage

```bash
python pinch_detector.py
```

* Show your hand to the webcam.
* Pinch (thumb tip + index tip) → highlights will appear.
* Press **Q** to quit.

---

## How It Works

* Tracks 21 hand landmarks with MediaPipe.
* Detects pinch when index tip (ID 8) is close to thumb tip (ID 4).
* Draws circles on fingertips when pinch is active.
* Flips video for a selfie view.

---

## License

MIT. Use responsibly.
