
# 🔍 ROI Change Detection Web App

This project is a **Flask-based web application** that uses OpenCV to detect changes within a user-defined **Region of Interest (ROI)** from a webcam feed. It performs color-based anomaly detection in the LAB color space and highlights changes in red.

---

## 📸 Features

- Live video stream from webcam.
- Manual selection of Region of Interest (ROI).
- Real-time detection of changes within the ROI.
- Web interface to view the annotated video stream.
- LAB color space comparison for robust detection.

---

## 🧰 Tech Stack

- Python 3.x  
- Flask  
- OpenCV  
- NumPy  

---

## 🚀 How It Works

1. On launching the script, a window prompts the user to select an ROI.
2. The selected region is stored and converted to LAB color space as the reference.
3. Each frame is processed in real-time, comparing the current ROI with the reference.
4. Changes in the 'a' and 'b' LAB channels are calculated using Euclidean distance.
5. If significant differences are found, bounding boxes are drawn over the detected changes.
6. The processed frame is streamed to a browser at `http://<your-ip>:5000/video`.

---

## 🖥️ Installation & Usage

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/roi-change-detector.git
cd roi-change-detector
```

### 2. Install Dependencies

Ensure Python 3 is installed, then:

```bash
pip install flask opencv-python numpy
```

### 3. Run the App

```bash
python app.py
```

> A window will pop up asking you to **select an ROI** on the first webcam frame.  
> Use the mouse to draw a rectangle and press ENTER or SPACE.

### 4. View Stream

Open a browser and go to:

```
http://<your-local-ip>:5000/video
```

Replace `<your-local-ip>` with your machine’s IP address (e.g., `192.168.1.10`).

---

## 📂 File Structure

```bash
roi-change-detector/
├── app.py          # Main Flask + OpenCV app
└── README.md       # Project documentation
```

---

## ⚠️ Notes

- The app will **exit** if no valid ROI is selected.
- Minimum contour area of `300` is used to ignore small noise.
- It uses webcam index `0`. Change `cv2.VideoCapture(0)` to use another camera if needed.

---

## 📄 License

MIT License — feel free to use, modify, and share.
