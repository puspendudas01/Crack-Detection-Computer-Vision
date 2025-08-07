from flask import Flask, Response
import cv2
import numpy as np

app = Flask(__name__)
cap = cv2.VideoCapture(0)

# Global ROI coordinates (x, y, w, h)
roi = None
reference_lab = None

def initialize_roi():
    global roi, reference_lab
    # Capture initial frame
    ret, frame = cap.read()
    if not ret:
        print("Error: Cannot read from webcam")
        exit()

    # Ask user to select ROI
    roi = cv2.selectROI("Select ROI", frame, fromCenter=False, showCrosshair=True)
    cv2.destroyWindow("Select ROI")

    x, y, w, h = roi
    if w == 0 or h == 0:
        print("Error: Invalid ROI selected")
        exit()

    # Store the reference LAB blurred image for difference comparison
    roi_img = frame[y:y+h, x:x+w]
    reference_lab = cv2.cvtColor(roi_img, cv2.COLOR_BGR2LAB)
    reference_lab = cv2.GaussianBlur(reference_lab, (7, 7), 0)

def process_frame(frame):
    global roi, reference_lab

    x, y, w, h = roi
    current_roi = frame[y:y+h, x:x+w]
    current_lab = cv2.cvtColor(current_roi, cv2.COLOR_BGR2LAB)
    blurred = cv2.GaussianBlur(current_lab, (7, 7), 0)

    # Compare 'a' and 'b' channels only
    diff = cv2.absdiff(reference_lab[:, :, 1:], blurred[:, :, 1:])
    mag = cv2.sqrt(diff[:, :, 0].astype(np.float32) ** 2 + diff[:, :, 1].astype(np.float32) ** 2)
    mag = np.uint8(mag)

    # Threshold and filter noise
    _, thresh = cv2.threshold(mag, 5, 255, cv2.THRESH_BINARY)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5))
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
    thresh = cv2.dilate(thresh, kernel, iterations=2)

    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Draw contours in ROI
    for cnt in contours:
        if cv2.contourArea(cnt) > 300:
            cx, cy, cw, ch = cv2.boundingRect(cnt)
            cv2.rectangle(current_roi, (cx, cy), (cx+cw, cy+ch), (0, 0, 255), 2)

    # Put annotated ROI back into original frame
    frame[y:y+h, x:x+w] = current_roi
    return frame

def generate_stream():
    while True:
        ret, frame = cap.read()
        if not ret:
            continue
        processed = process_frame(frame)
        _, jpeg = cv2.imencode('.jpg', processed)
        frame_bytes = jpeg.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/video')
def video_feed():
    return Response(generate_stream(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    initialize_roi()  # Select ROI once before streaming
    print("Client streaming started: http://<your-ip>:5000/video")
    app.run(host='0.0.0.0', port=5000, debug=False)
