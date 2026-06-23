# ANPR-SmartVehicleVerification

ANPR-SmartVehicleVerification is an AI-powered Automatic Number Plate Recognition (ANPR) and Smart Vehicle Verification System built using YOLOv8, PaddleOCR, ByteTrack, OpenCV, and Plotly.

The system can detect vehicle number plates from images and live webcam streams, extract text using OCR, intelligently correct OCR mistakes, validate vehicle information using an RTO database, track vehicles in real time, maintain evidence records, monitor watchlisted vehicles, generate reports, and provide analytics dashboards.

---

# Overview

This project combines Computer Vision, OCR, Vehicle Tracking, Data Analytics, and Reporting into a single system.

Main capabilities:

- Vehicle Number Plate Detection
- OCR-Based Plate Recognition
- OCR Error Correction
- Vehicle Verification using RTO Database
- Multi-Vehicle Tracking using ByteTrack
- Evidence Collection System
- Watchlist Monitoring
- Vehicle Search System
- Vehicle History Reports
- Analytics Dashboard
- OpenStreetMap Integration
- Real-Time Webcam Monitoring

---

# System Architecture

The Smart Vehicle Verification System follows a modular pipeline architecture that performs vehicle identification, verification, tracking, monitoring, and reporting in real time.

```text
                  ┌─────────────────────┐
                  │   Image / Webcam    │
                  │      Input Feed     │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │YOLOv8 Plate Detector│
                  │Detect Number Plates │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │ Plate Crop Generator│
                  │ Extract Plate Region│
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │      PaddleOCR      │
                  │ Read Plate Text     │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │    Plate Parser     │
                  │ Format Validation   │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │   RTO Database      │
                  │ Vehicle Verification│
                  └──────────┬──────────┘
                             │
                 ┌───────────┼───────────┐
                 │           │           │
                 ▼           ▼           ▼

       ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
       │ Watchlist   │ │ Evidence    │ │ ByteTrack   │
       │ Monitoring  │ │ Collection  │ │ Tracking    │
       └──────┬──────┘ └──────┬──────┘ └──────┬──────┘
              │               │               │
              └───────┬───────┴───────┬───────┘
                      │               │
                      ▼               ▼

            ┌─────────────────────┐
            │ Detection Database  │
            │  CSV Log Storage    │
            └──────────┬──────────┘
                       │
          ┌────────────┼────────────┐
          │            │            │
          ▼            ▼            ▼

 ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
 │ Search      │ │ Reports     │ │ Dashboard   │
 │ Vehicle     │ │ Generation  │ │ Analytics   │
 └─────────────┘ └─────────────┘ └─────────────┘
```

## Workflow

### 1. Input Acquisition

The system accepts input from:

- Uploaded Images
- Live Webcam Streams

### 2. Number Plate Detection

YOLOv8 detects vehicle number plates and extracts their bounding box coordinates.

### 3. OCR Recognition

PaddleOCR reads the detected plate region and extracts the vehicle registration number.

### 4. Vehicle Verification

The detected plate is validated using the RTO database.

The system extracts:

- State
- District
- RTO Office
- Registration Series
- Registration Number
- Geographic Coordinates

### 5. Vehicle Tracking

ByteTrack assigns unique Track IDs and maintains vehicle identity across multiple frames.

### 6. Watchlist Monitoring

Detected vehicles are checked against the watchlist database.

If a match is found:

```text
WATCHLIST VEHICLE DETECTED
```

is triggered.

### 7. Evidence Collection

The system automatically stores:

- Detection Images
- Confidence Scores
- Metadata
- Detection Timestamps

### 8. Data Logging

All detections are stored in:

```text
data/detections.csv
```

for future analysis and reporting.

### 9. Output Generation

The processed information is used to generate:

- Vehicle Reports
- Vehicle History Reports
- Analytics Dashboards
- Evidence Galleries
- Vehicle Search Results

---

# Features

## Number Plate Detection

The system uses YOLOv8 to detect vehicle number plates.

Features:

- Single vehicle detection
- Multiple vehicle detection
- Real-time webcam detection
- Image-based detection
- High-speed inference

---

## OCR Recognition

The detected number plate is processed using PaddleOCR.

Features:

- OCR confidence score
- Automatic text extraction
- Supports Indian vehicle registration plates
- Multi-line text handling

---

---

## Vehicle Verification

The system validates detected vehicle numbers using the RTO database.

Extracted Information:

- State Name
- State Code
- RTO Code
- RTO Office
- District
- Registration Series
- Registration Number
- Latitude
- Longitude
- Map URL

Example:

```text
Plate Number : TN59BE0939
State        : Tamil Nadu
District     : Madurai
RTO Office   : Melur
```

---

## Multi-Vehicle Tracking

ByteTrack is used to track vehicles.

Features:

- Unique Track ID generation
- Vehicle identity persistence
- Multiple vehicle support
- Duplicate OCR reduction
- Duplicate logging prevention

Example:

```text
Vehicle A -> Track ID 5
Vehicle B -> Track ID 8
Vehicle C -> Track ID 12
```

---

## Evidence Collection System

The system automatically stores evidence for detected vehicles.

Stored Information:

- Vehicle image
- Timestamp
- Confidence score
- Vehicle details
- Watchlist status

Example Structure:

```text
evidence/
└── TN59BE0939/
    ├── metadata.json
    ├── 20260623_102301_89.jpg
    └── WATCHLIST_20260623_102501_92.jpg
```

---

## Watchlist Monitoring

The system can monitor suspicious vehicles.

Features:

- Add vehicle
- Remove vehicle
- Search vehicle
- View watchlist
- Automatic watchlist detection

Example:

```json
{
    "TN59BE0939": {
        "reason": "Stolen Vehicle",
        "added_on": "23-06-2026 12:00:00"
    }
}
```

When detected:

```text
WATCHLIST VEHICLE DETECTED
TN59BE0939
```

---

## Vehicle Search System

Search previously detected vehicles.

Displays:

- Vehicle Number
- State
- District
- RTO Office
- Detection Count
- Highest Confidence
- First Seen
- Last Seen
- Watchlist Status

---

## Vehicle History Reports

Generate detailed HTML history reports.

Report includes:

- Vehicle Information
- Detection Timeline
- Evidence Gallery
- Vehicle Statistics
- Location Map
- Watchlist Status

---

## Analytics Dashboard

Interactive dashboard built using Plotly.

Dashboard includes:

### Statistics

- Total Detections
- Unique Vehicles
- Average Confidence
- Most Frequently Detected Vehicle

### Charts

- Vehicle Frequency
- State Distribution
- Confidence Trend
- Detection Timeline

### Tables

- Top Vehicles
- Top States
- Top RTO Offices

---

## OpenStreetMap Integration

Automatically opens map locations for verified vehicles.

Features:

- Latitude/Longitude support
- Interactive maps
- Vehicle location visualization

---

# Project Structure

```text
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
│   ├── plate_parser.py
│   ├── ocr_intelligence.py
│   ├── evidence_manager.py
│   ├── map_viewer.py
│   └── ...
│
├── upload_detect.py
├── webcam_detect.py
├── search_vehicle.py
├── vehicle_history.py
├── dashboard_generator.py
├── watchlist_manager.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/Sabithulla-16/ANPR-SmartVehicleVerification.git

cd ANPR-SmartVehicleVerification
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Usage

## Detect Vehicle From Image

```bash
python upload_detect.py
```

Example:

```text
Enter image path:
images/car.jpg
```

Outputs:

- Vehicle Information
- Annotated Image
- Verification Report
- Map Location

---

## Real-Time Webcam Detection

```bash
python webcam_detect.py
```

Capabilities:

- Real-time detection
- Multi-vehicle tracking
- Watchlist monitoring
- Evidence collection
- CSV logging

---

## Manage Watchlist

```bash
python watchlist_manager.py
```

Options:

```text
1. View Watchlist
2. Add Vehicle
3. Remove Vehicle
4. Search Vehicle
5. Exit
```

---

## Search Vehicle

```bash
python search_vehicle.py
```

Example:

```text
Enter Vehicle Number:
TN59BE0939
```

---

## Generate Vehicle History Report

```bash
python vehicle_history.py
```

Output:

```text
reports/history_TN59BE0939.html
```

---

## Generate Analytics Dashboard

```bash
python dashboard_generator.py
```

Output:

```text
dashboard/dashboard.html
```

---

# Technologies Used

```text
Python
YOLOv8
PaddleOCR
ByteTrack
OpenCV
Pandas
Plotly
RapidFuzz
NumPy
OpenStreetMap
```

---

# Applications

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

# Future Enhancements

- FastAPI Backend
- REST API Support
- Multi-Camera Support
- Vehicle Type Classification
- Vehicle Color Detection
- Mobile Application
- Cloud Deployment
- Telegram Alerts
- Email Notifications
- Centralized Database
- GPS Integration

---

# Author

Sabithulla

Electronics and Communication Engineering Student

Areas of Interest:

- Artificial Intelligence
- Computer Vision
- Embedded Systems
- IoT
- Agentic AI

GitHub:

```text
https://github.com/Sabithulla-16
```

---

# License

This project is intended for educational, research, and demonstration purposes.

---

# Support

If you found this project useful:

- Star the repository
- Fork the repository
- Share it with others
- Contribute improvements

---

ANPR-SmartVehicleVerification is an end-to-end AI-powered platform for vehicle detection, number plate recognition, vehicle verification, tracking, watchlist monitoring, evidence collection, reporting, and analytics.