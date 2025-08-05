# AWS Architecture Performance Assessment Tool

🎯 **Purpose**: Help cloud architects and engineering teams assess AWS architecture diagrams for performance optimization using the AWS Well-Architected Framework.

## 🏗️ Architecture

- **Frontend**: React.js + TailwindCSS (Port 3000)
- **Backend**: Python FastAPI + OpenCV + Tesseract OCR (Port 8000)
- **Storage**: Local file system
- **All dependencies**: Free/Open Source

## 🚀 Quick Start

### Prerequisites
- Node.js (v16+)
- Python (3.8+)
- Tesseract OCR

### Installation

1. **Install Tesseract OCR**:
   - Windows: Download from [GitHub releases](https://github.com/UB-Mannheim/tesseract/wiki)
   - macOS: `brew install tesseract`
   - Ubuntu: `sudo apt install tesseract-ocr`

2. **Backend Setup**:
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

3. **Frontend Setup**:
```bash
cd frontend
npm install
npm start
```

4. **Access Application**: http://localhost:3000

## 🧩 Features

### ✅ Implemented
- 📤 **Image Upload**: Upload AWS architecture diagrams (PNG, JPG, SVG)
- 📝 **Input Form**: Workload parameters (TPS, Traffic Pattern, SLA, etc.)
- 🔍 **OCR Analysis**: Detect AWS services from diagrams
- 📊 **Assessment Engine**: Evaluate against AWS Well-Architected Framework
- 📈 **Results Display**: Recommendations and scorecard
- 📄 **Export**: Download results as JSON

### 🎯 Assessment Pillars
1. **Operational Excellence**: Infrastructure as Code, monitoring
2. **Reliability**: Multi-AZ, disaster recovery, fault tolerance
3. **Performance Efficiency**: Right-sizing, CDN, caching
4. **Cost Optimization**: Reserved instances, auto-scaling

## 📁 Project Structure

```
├── frontend/                 # React application
│   ├── src/
│   │   ├── components/      # Reusable components
│   │   ├── pages/          # Main pages
│   │   └── utils/          # Utilities
│   └── package.json
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── models/         # Data models
│   │   ├── services/       # Business logic
│   │   └── api/           # API endpoints
│   ├── main.py
│   └── requirements.txt
└── README.md
```

## 🔧 API Endpoints

- `POST /upload`: Upload architecture diagram
- `POST /analyze`: Analyze architecture with parameters
- `GET /health`: Health check

## 📈 Example Use Case

**Input**:
- Architecture diagram with EC2, RDS, S3
- TPS: 5000, Traffic: Seasonal, SLA: 99.99%

**Output**:
- Detected services: EC2, RDS, S3, CloudFront
- Suggestions: Replace EC2 with Lambda, Multi-AZ deployment
- Scorecard across all pillars

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

MIT License - feel free to use and modify! 