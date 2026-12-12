# Vehicle Intelligence Platform
### Multi-Modal AI System | Computer Vision, Python & Data Engineering

## 1. Project Overview

The Vehicle Intelligence Platform is a multi-modal application designed to process vehicle images, customer service requests, and vehicle metadata to generate structured vehicle service records.

The platform combines computer vision, Python-based customer intent extraction, vehicle metadata retrieval, and API integration.

## 2. Project Objectives

- Detect vehicle categories from uploaded images.
- Extract customer intent and reported vehicle damage from text.
- Retrieve vehicle specifications from a vehicle metadata dataset.
- Determine service urgency and priority.
- Generate structured JSON service records.
- Provide a web interface for users to interact with the system.

## 3. System Architecture

The application consists of three main layers:

**Frontend**
- Streamlit
- Image upload
- Customer message input
- Vehicle name input
- Structured results display

**Backend**
- FastAPI
- Image processing
- Customer intent extraction
- Vehicle metadata retrieval
- Service record generation

**Machine Learning and Data**
- YOLO11n pretrained vehicle detection model
- ONNX Runtime inference
- OpenCV image processing
- CarDekho vehicle metadata dataset
- Python rule-based customer intent extraction

## 4. Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Computer Vision | YOLO11n, OpenCV |
| Model Inference | ONNX Runtime |
| API | FastAPI |
| Frontend | Streamlit |
| Data Processing | Pandas, NumPy |
| Dataset | CarDekho |
| Deployment | Render, Streamlit Community Cloud |
| Version Control | Git, GitHub |

## 5. Application Workflow

1. User uploads a vehicle image.
2. The backend processes the image using the ONNX vehicle detection model.
3. Customer text is analyzed using Python keyword-based rules.
4. Vehicle metadata is retrieved using the entered vehicle name.
5. The application combines the outputs into a structured service record.
6. The frontend displays the results and provides JSON output.

## 6. Project Structure

```text
Vehicle_Intelligence_Platform/
│
├── api/
│   └── main.py
│
├── datasets/
│   ├── vehicle_classification/
│   ├── damage_detection/
│   ├── customer_support/
│   └── vehicle_metadata/
│
├── frontend/
│   └── app.py
│
├── models/
│
├── notebooks/
│
├── outputs/
│
├── src/
│   ├── vehicle_classification/
│   ├── damage_detection/
│   ├── customer_intent/
│   ├── metadata/
│   └── integration/
│
├── tests/
├── requirements.txt
├── yolo11n.onnx
└── README.md
```

## 7. Deployment Links

- **Live Application:** https://vehicle-intelligence-platform-skwwyjp7x4qwyu6uru6geh.streamlit.app/
- **Backend API:** https://vehicle-intelligence-api-9sj9.onrender.com/
- **API Documentation:** https://vehicle-intelligence-api-9sj9.onrender.com/docs
- **GitHub Repository:** https://github.com/MaAziz007/Vehicle-Intelligence-Platform

## 8. Local Installation

Clone the repository:

```bash
git clone https://github.com/MaAziz007/Vehicle-Intelligence-Platform.git
```

Navigate to the project directory:

```bash
cd Vehicle-Intelligence-Platform
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the backend:

```bash
uvicorn api.main:app --reload
```

Run the frontend in another terminal:

```bash
streamlit run frontend/app.py
```

## 9. Current Implementation and Limitations

- Vehicle classification uses a pretrained YOLO11n model exported to ONNX format.
- Vehicle detection supports the relevant COCO categories: car, motorcycle, bus and truck.
- Customer intent and damage keywords are currently extracted using Python rule-based logic rather than an integrated LLM.
- The experimental damage detection model was trained using an annotated dataset, but its validation performance was insufficient for reliable production use. Its predictions are not currently used in the final service record.
- Vehicle metadata is retrieved through text-based matching against the CarDekho dataset. It is not automatically identified from the vehicle image.

## 10. Future Enhancements

- Integrate an LLM for natural-language customer intent extraction.
- Improve damage detection using a larger, better-annotated dataset.
- Implement vehicle make and model recognition.
- Improve metadata matching and validation.
- Add database storage for service records.
- Implement authentication and service history tracking.

## 11. Conclusion

The Vehicle Intelligence Platform demonstrates an end-to-end application integrating computer vision inference, Python-based text processing, vehicle metadata retrieval, REST API development and cloud deployment.

The project provides a foundation for developing intelligent vehicle service management systems.