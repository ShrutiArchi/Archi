from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
from typing import Optional
import json
import shutil

from app.models.assessment import AssessmentRequest, AssessmentResponse
from app.services.image_processor import ImageProcessor
from app.services.assessment_engine import AssessmentEngine

# Initialize FastAPI app
app = FastAPI(
    title="AWS Architecture Performance Assessment Tool",
    description="Analyze AWS architecture diagrams using Well-Architected Framework",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create uploads directory
os.makedirs("uploads", exist_ok=True)

# Initialize services
image_processor = ImageProcessor()
assessment_engine = AssessmentEngine()

@app.get("/")
async def root():
    return {"message": "AWS Architecture Performance Assessment Tool API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "API is running"}

@app.post("/debug/ocr")
async def debug_ocr(file: UploadFile = File(...)):
    """Debug endpoint to show OCR text extraction results"""
    try:
        # Save uploaded file
        file_path = f"uploads/debug_{file.filename}"
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Load and preprocess image
        import cv2
        image = cv2.imread(file_path)
        
        if image is None:
            return {"error": "Could not load image", "file_path": file_path}
        
        # Convert to grayscale and preprocess
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        processed_image = image_processor._preprocess_for_ocr(gray)
        
        # Extract text using available methods
        extracted_text = image_processor._extract_text_multiple_methods(processed_image)
        
        # Try to detect services
        detected_services = image_processor._detect_services_from_text(extracted_text)
        
        return {
            "filename": file.filename,
            "file_path": file_path,
            "extracted_text": extracted_text,
            "text_length": len(extracted_text.strip()),
            "detected_services": [{"name": s.service_name, "confidence": s.confidence} for s in detected_services],
            "easyocr_available": image_processor.EASYOCR_AVAILABLE if hasattr(image_processor, 'EASYOCR_AVAILABLE') else False,
            "tesseract_available": image_processor.TESSERACT_AVAILABLE if hasattr(image_processor, 'TESSERACT_AVAILABLE') else False
        }
    
    except Exception as e:
        return {"error": str(e), "type": type(e).__name__}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...), cloud_provider: str = Form("auto")):
    if file.content_type not in ["image/jpeg", "image/png", "image/svg+xml"]:
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a JPEG, PNG, or SVG image.")
    
    file_location = f"uploads/{file.filename}"
    
    # Create uploads directory if it doesn't exist
    os.makedirs("uploads", exist_ok=True)
    
    with open(file_location, "wb+") as file_object:
        shutil.copyfileobj(file.file, file_object)
    
    # Process image and detect services
    processor = ImageProcessor()
    detected_services = await processor.process_image(file_location, cloud_provider)
    
    return {
        "filename": file.filename,
        "file_path": file_location,
        "detected_services": [
            {
                "service_name": service.service_name,
                "cloud_provider": service.cloud_provider,
                "service_category": service.service_category,
                "confidence": service.confidence,
                "generic_type": service.generic_type
            } for service in detected_services
        ]
    }

@app.post("/analyze", response_model=AssessmentResponse)
async def analyze_architecture(
    file_path: str = Form(...),
    cloud_provider: str = Form("auto"),
    workload_type: str = Form(...),
    tps: int = Form(...),
    traffic_pattern: str = Form(...),
    availability_sla: str = Form(...),
    latency_requirements: str = Form(...),
    cost_constraints: str = Form(...),
    scalability_needs: str = Form(...),
    operational_excellence: str = Form(...),
    # Enhanced inputs for better recommendations
    security_requirements: str = Form(...),
    compliance_needs: str = Form(""),
    data_sensitivity: str = Form(...),
    geographic_scope: str = Form(""),
    business_criticality: str = Form(...),
    current_pain_points: str = Form(""),
    budget_range: str = Form(...),
    team_expertise: str = Form(...),
    deployment_preference: str = Form(""),
    integration_requirements: str = Form(""),
    backup_recovery_rpo: str = Form(""),
    backup_recovery_rto: str = Form(""),
    monitoring_requirements: str = Form(""),
    auto_scaling_triggers: str = Form("")
):
    """Analyze architecture and generate assessment"""
    try:
        # Create assessment request
        request = AssessmentRequest(
            file_path=file_path,
            cloud_provider=cloud_provider,
            workload_type=workload_type,
            tps=tps,
            traffic_pattern=traffic_pattern,
            availability_sla=availability_sla,
            latency_requirements=latency_requirements,
            cost_constraints=cost_constraints,
            scalability_needs=scalability_needs,
            operational_excellence=operational_excellence,
            security_requirements=security_requirements,
            compliance_needs=compliance_needs,
            data_sensitivity=data_sensitivity,
            geographic_scope=geographic_scope,
            business_criticality=business_criticality,
            current_pain_points=current_pain_points,
            budget_range=budget_range,
            team_expertise=team_expertise,
            deployment_preference=deployment_preference,
            integration_requirements=integration_requirements,
            backup_recovery_rpo=backup_recovery_rpo,
            backup_recovery_rto=backup_recovery_rto,
            monitoring_requirements=monitoring_requirements,
            auto_scaling_triggers=auto_scaling_triggers
        )
        
        # Get detected services from image
        detected_services = await image_processor.process_image(file_path)
        
        # Generate assessment
        assessment = await assessment_engine.assess_architecture(request, detected_services)
        
        return assessment
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing architecture: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000) 