from ultralytics import YOLO
import cv2


class VisionAgent:

    def __init__(self):
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)

    def detect(self):

        ret, frame = self.cap.read()

        if not ret:
            return {
                'status': 'camera_error'
            }

        results = self.model(frame)

        detected_objects = []

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                conf = float(box.conf[0])

                detected_objects.append({
                    'class_id': cls,
                    'confidence': conf
                })

        print('[Vision Agent] Detection Finished')

        return {
            'objects': detected_objects
        }
