# 🚗 ANPR-SmartVehicleVerification

An AI-powered Automatic Number Plate Recognition (ANPR) and Smart Vehicle Verification System built using YOLOv8, PaddleOCR, ByteTrack, RTO Intelligence, Watchlist Monitoring, Evidence Collection, Analytics Dashboard, Vehicle Search, and Interactive Reporting.

This system automatically detects vehicle number plates from images and live webcam streams, extracts text using OCR, corrects OCR mistakes using an intelligent correction engine, validates vehicle registration details using an RTO database, tracks vehicles across frames, maintains evidence records, supports watchlist vehicles, generates professional reports, and provides analytics dashboards for law enforcement, security checkpoints, smart parking, toll gates, and vehicle monitoring systems.

---

# ✨ Features

## 🚘 Automatic Number Plate Detection

- YOLOv8-based vehicle number plate detection
- Supports images and live webcam feeds
- Multiple vehicle detection in a single frame
- High-speed real-time processing

---

## 🔍 OCR-Based Number Plate Reading

- PaddleOCR integration
- Automatic text extraction from detected plates
- Supports Indian vehicle registration formats
- Confidence scoring for OCR predictions

---

## 🗺️ RTO Intelligence System

Extracts:

- State Name
- State Code
- District
- RTO Office
- Registration Series
- Registration Number
- Latitude
- Longitude
- Map Location

Example:

TN59BE0939

↓

State: Tamil Nadu
District: Madurai
RTO: Melur

---

## 🎯 Multi-Vehicle Tracking

Powered by ByteTrack.

Capabilities:

- Track multiple vehicles simultaneously
- Assign unique Track IDs
- Maintain identity across frames
- Avoid duplicate logging
- Prevent repeated OCR processing

Example:

Vehicle 1 → Track ID 5
Vehicle 2 → Track ID 8
Vehicle 3 → Track ID 12

---

## 📷 Evidence Collection System

Automatically stores evidence for detected vehicles.

Evidence includes:

- Detection image
- Timestamp
- Confidence score
- Vehicle details
- Watchlist status

Structure:

evidence/
└── TN59BE0939/
├── metadata.json
├── 20260623_102301_89.jpg
└── WATCHLIST_20260623_102501_92.jpg

---

## 🚨 Watchlist Monitoring System

Add suspicious vehicles to a watchlist.

Capabilities:

- Add vehicle
- Remove vehicle
- Search vehicle
- View watchlist

Example:

{
  "TN59BE0939": {
    "reason": "Stolen Vehicle",
    "added_on": "23-06-2026 12:00:00"
  }
}

When detected:

🚨 WATCHLIST VEHICLE DETECTED

Special evidence images are created automatically.

---

## 📄 Smart Vehicle Report Generation

Generates professional HTML reports containing:

- Vehicle Number
- State
- District
- RTO Office
- Series
- Registration Number
- Confidence Score
- Watchlist Status
- Detection Image
- Map Location
- Timestamp

---

## 📜 Vehicle History Reports

Generate complete history reports for any detected vehicle.

Includes:

- First Seen
- Last Seen
- Total Detections
- Highest Confidence
- Watchlist Status
- Detection Timeline
- Evidence Gallery
- Vehicle Location Map

---

## 🔎 Vehicle Search System

Search any vehicle from stored detections.

Displays:

- Vehicle Information
- State
- District
- RTO
- Detection Count
- Confidence Score
- First Seen
- Last Seen
- Watchlist Status

---

## 📊 Analytics Dashboard

Interactive dashboard built using Plotly.

Includes:

### Detection Statistics

- Total Detections
- Unique Vehicles
- Average Confidence
- Most Detected Vehicle

### Charts

- Vehicle Frequency
- State Distribution
- Confidence Trend
- Detection Timeline

### Analytics Tables

- Top Vehicles
- Top States
- Top RTO Offices

---

## 🎨 HUD Visualization

Advanced overlay visualization showing:

- Plate Number
- Confidence
- State
- District
- Track ID
- Watchlist Alert

Rendered directly on image or webcam stream.

---

## 🗺️ OpenStreetMap Integration

Automatically opens vehicle location.

Features:

- Interactive Maps
- Latitude / Longitude Support
- RTO Location Visualization

---

# 🏗️ Project Structure

ANPR-SmartVehicleVerification/
│
├── data/
│   ├── rto_database.json
│   ├── watchlist.json
│   └── detections.csv
│
├── models/
│   └── best.pt
│
├── evidence/
│
├── dashboard/
│
├── reports/
│
├── outputs/
│
├── utils/
│   ├── plate_reader.py
│   ├── ocr_intelligence.py
│   ├── evidence_manager.py
│   ├── map_viewer.py
│   └── ...
│
├── webcam_detect.py
├── upload_detect.py
├── search_vehicle.py
├── vehicle_history.py
├── dashboard_generator.py
├── watchlist_manager.py
│
├── requirements.txt
└── README.md

---

# ⚙️ Installation

## Clone Repository

```

git clone https://github.com/Sabithulla-16/ANPR-SmartVehicleVerification.git

cd ANPR-SmartVehicleVerification

```

---

## Create Virtual Environment

```

python -m venv venv

```

Windows:

```

venv\Scripts\activate

```

Linux/Mac:

```

source venv/bin/activate

```

---

## Install Dependencies

```

pip install -r requirements.txt

```

---

# 🚀 Usage

## 1. Detect Vehicle From Image

```

python upload_detect.py

```

```

Enter image path:

images/test.jpg

```

Outputs:

- Detection Image
- Vehicle Report
- Vehicle Information
- Map Location

---

## 2. Live Webcam Detection

```

python webcam_detect.py

```

Features:

- Real-time ANPR
- Multi-Vehicle Tracking
- Watchlist Detection
- Evidence Collection
- CSV Logging

---

## 3. Manage Watchlist

```

python watchlist_manager.py

```

Options:

1. View Watchlist
2. Add Vehicle
3. Remove Vehicle
4. Search Vehicle
5. Exit

---

## 4. Search Vehicle

```

python search_vehicle.py

```

```

Enter:

TN59BE0939

```

Displays complete vehicle history.

---

## 5. Generate Vehicle History Report

```

python vehicle_history.py

```

Outputs:

reports/history_TN59BE0939.html

---

## 6. Analytics Dashboard

```

python dashboard_generator.py

```

Outputs:

dashboard/dashboard.html

---

# 🧠 Technologies Used

- Python
- YOLOv8
- PaddleOCR
- ByteTrack
- OpenCV
- Pandas
- Plotly
- RapidFuzz
- NumPy
- OpenStreetMap

---

# 🎯 Real World Applications

- Traffic Monitoring
- Smart Parking Systems
- Toll Gate Automation
- Vehicle Verification
- Security Checkpoints
- Smart City Surveillance
- Stolen Vehicle Detection
- Law Enforcement Systems
- Campus Vehicle Monitoring
- Industrial Entry Monitoring

---

# 🔮 Future Enhancements

- FastAPI Backend
- Web Dashboard
- REST API Support
- Multi-Camera Support
- Face Recognition Integration
- Vehicle Color Detection
- Vehicle Type Classification
- Cloud Deployment
- GPS Integration
- Mobile Application
- Automatic Alert System
- Telegram Notifications
- Email Notifications
- Centralized Database

---

# 👨‍💻 Author

Sabithulla

Electronics and Communication Engineering Student

AI • Computer Vision • Embedded Systems • IoT • Agentic AI

GitHub: https://github.com/Sabithulla-16

---

# ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

🚀 Contribute improvements

📢 Share with others

---

ANPR Smart Vehicle Verification System — AI-Powered Vehicle Detection, Recognition, Verification, Tracking, Reporting, Analytics, and Watchlist Monitoring Platform.