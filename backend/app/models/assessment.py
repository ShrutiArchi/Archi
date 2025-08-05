from pydantic import BaseModel
from typing import Optional, List
from enum import Enum

class WorkloadType(str, Enum):
    WEB_APPLICATION = "Web Application"
    API_SERVICE = "API Service"
    DATA_PROCESSING = "Data Processing"
    MICROSERVICES = "Microservices"
    SERVERLESS = "Serverless"
    MACHINE_LEARNING = "Machine Learning"
    IOT = "IoT Application"
    MOBILE_BACKEND = "Mobile Backend"

class TrafficPattern(str, Enum):
    STEADY = "Steady"
    PREDICTABLE_PEAKS = "Predictable peaks"
    UNPREDICTABLE_SPIKES = "Unpredictable spikes"
    BATCH_PROCESSING = "Batch processing"

class AvailabilitySLA(str, Enum):
    BASIC = "99%"
    STANDARD = "99.9%"
    HIGH = "99.99%"
    CRITICAL = "99.999%"

class LatencyRequirements(str, Enum):
    RELAXED = "Relaxed (>1s)"
    STANDARD = "Standard (100ms-1s)"
    LOW = "Low latency (<100ms)"
    REAL_TIME = "Real-time (<10ms)"

class ScalabilityNeeds(str, Enum):
    FIXED = "Fixed capacity"
    AUTO = "Auto-scaling"
    MANUAL = "Manual scaling"

class CloudProvider(str, Enum):
    AUTO_DETECT = "auto"
    AWS = "aws"
    AZURE = "azure"
    GCP = "gcp"
    MULTI_CLOUD = "multi"
    OTHER = "other"

class AssessmentRequest(BaseModel):
    file_path: str
    
    # Cloud Provider Selection
    cloud_provider: CloudProvider = CloudProvider.AUTO_DETECT
    
    # Basic workload information
    workload_type: str
    tps: int
    traffic_pattern: str
    availability_sla: str
    latency_requirements: str
    cost_constraints: str
    scalability_needs: str
    operational_excellence: str
    
    # Enhanced inputs for better recommendations
    security_requirements: str
    compliance_needs: Optional[str] = ""
    data_sensitivity: str
    geographic_scope: Optional[str] = ""
    business_criticality: str
    current_pain_points: Optional[str] = ""
    budget_range: str
    team_expertise: str
    deployment_preference: Optional[str] = ""
    integration_requirements: Optional[str] = ""
    backup_recovery_rpo: Optional[str] = ""
    backup_recovery_rto: Optional[str] = ""
    monitoring_requirements: Optional[str] = ""
    auto_scaling_triggers: Optional[str] = ""

class ServiceDetection(BaseModel):
    service_name: str
    cloud_provider: str
    service_category: str
    confidence: float
    generic_type: str  # e.g., "compute", "storage", "database"

class PillarScore(BaseModel):
    name: str
    score: int
    max_score: int
    recommendations: List[str]
    detected_issues: List[str]

class AssessmentResponse(BaseModel):
    detected_services: List[ServiceDetection]
    detected_cloud_provider: str
    assessment_framework: str  # e.g., "AWS Well-Architected", "Universal Cloud Framework"
    overall_score: int
    pillar_scores: List[PillarScore]
    summary: str
    critical_recommendations: List[str]
    estimated_cost_impact: str
    performance_impact: str 