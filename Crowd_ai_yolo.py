import cv2
import requests
from ultralytics import YOLO

# ESP8266 IP ADDRESS
ESP_IP = "10.221.102.33"   # change if different

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

print("AI Crowd Monitoring Started")

while True:

    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLO detection
    results = model(frame)

    person_count = 0

    for r in results:
        boxes = r.boxes

        for box in boxes:
            cls = int(box.cls[0])

            # class 0 = person
            if cls == 0:

                person_count += 1

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)
                cv2.putText(frame,"Person",(x1,y1-10),
                cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),2)

    # Risk logic
    if person_count > 1:
        risk = 1
        status = "DANGER"
    else:
        risk = 0
        status = "SAFE"

    # Send data to ESP8266
    try:
        url = f"http://{ESP_IP}/update?count={person_count}&risk={risk}"
        requests.get(url, timeout=1)
    except:
        print("ESP8266 not connected")

    # Display information
    cv2.putText(frame,f"Persons: {person_count}",(20,40),
    cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,255),2)

    cv2.putText(frame,f"Status: {status}",(20,80),
    cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

    cv2.imshow("Crowd Monitoring AI", frame)

    # Print in terminal
    print(f"Persons: {person_count} | Status: {status}")

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
