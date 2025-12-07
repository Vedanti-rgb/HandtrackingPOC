import cv2
import numpy as np

cap = cv2.VideoCapture(0)

# BETTER HSV RANGE FOR INDIAN SKIN
lower_skin = np.array([0, 20, 70])
upper_skin = np.array([20, 255, 255])

# Virtual rectangle
x1, y1 = 200, 150
x2, y2 = 440, 330

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Skin mask
    mask = cv2.inRange(hsv, lower_skin, upper_skin)

    # Clean mask
    mask = cv2.GaussianBlur(mask, (5, 5), 0)
    mask = cv2.erode(mask, None, iterations=2)
    mask = cv2.dilate(mask, None, iterations=2)

    # Remove upper half of frame (face region)
    mask[0:150, :] = 0

    # Find contours
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    hand_center = None

    if contours:
        # Filter small junk
        contours = [cnt for cnt in contours if cv2.contourArea(cnt) > 3000]

        if contours:
            max_contour = max(contours, key=cv2.contourArea)

            M = cv2.moments(max_contour)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                hand_center = (cx, cy)

                cv2.circle(frame, hand_center, 8, (0, 255, 255), -1)

                dist = min(
                    abs(cx - x1),
                    abs(cx - x2),
                    abs(cy - y1),
                    abs(cy - y2)
                )

                if dist > 100:
                    state = "SAFE"
                    color = (0, 255, 0)
                elif dist > 40:
                    state = "WARNING"
                    color = (0, 255, 255)
                else:
                    state = "DANGER"
                    color = (0, 0, 255)

                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 3)
                cv2.putText(frame, state, (20, 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)

                if state == "DANGER":
                    cv2.putText(frame, "DANGER DANGER", (200, 100),
                                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 4)

    # Always display rectangle
    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)

    cv2.imshow("Mask", mask)
    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
