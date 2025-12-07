# Hand Tracking POC – Real-Time Detection Prototype

This repository contains a **Proof-of-Concept (POC)** built as part of an assignment.
The objective is to create a real-time hand-tracking system **without using MediaPipe, OpenPose, or any cloud-based AI APIs**.
The system tracks the user's hand position from a webcam feed and triggers a visual warning when the hand approaches a virtual object on the screen.

---

## 🎯 Objective

The prototype demonstrates:

* Real-time hand detection using **only OpenCV** (no pre-trained ML models)
* Tracking the hand’s centroid/contour
* A virtual object rendered on screen
* Collision detection: When the hand enters the object's boundary, it displays:

```
⚠️ DANGER DANGER
```

---

## 🧠 How the System Works

Since advanced hand-tracking libraries are restricted, the system uses:

* **Color segmentation / thresholding**
* **Contour detection** to locate the hand
* **Centroid calculation** for tracking
* **Distance + boundary check** for triggering alerts
* **Basic computer vision logic**, not AI models

This keeps the logic simple, transparent, and fully custom.

---

## 📂 Project Structure

```
HandtrackingPOC/
│
├── objgame.py        # Main hand-tracking code
└── README.md         # Project documentation
```
## ▶️ How to Run

Install required packages:

```
pip install numpy opencv-python pygame
```

Run the script:

```
python objgame.py
```

The webcam window will open.
Move your hand toward the virtual object on the screen — the alert will appear when you touch the boundary.

---

##  Restrictions Followed

This project **does NOT** use:

* MediaPipe 
* OpenPose 
* Cloud AI APIs 
* Pretrained hand models 

Only **OpenCV + custom logic** is implemented.

---

## ✨ Notes

* Works best in good lighting.
* Background contrast affects detection quality.
* This is a POC, not a production-grade hand tracker.

---

## 👩‍💻 Author

**Vedanti Tulankar**
Hand Tracking POC — 2025
