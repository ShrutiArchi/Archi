import React, { useState } from 'react';
import { ArrowLeft, Send, Eye, CheckCircle } from 'lucide-react';
import axios from 'axios';

const AssessmentForm = ({ uploadedImage, detectedServices, onSubmit, onBack, setIsLoading }) => {
  const [formData, setFormData] = useState({
    // Cloud Provider Selection
    cloud_provider: 'auto',
    
    // Basic workload information
    workload_type: '',
    tps: '',
    traffic_pattern: '',
    availability_sla: '',
    latency_requirements: '',
    cost_constraints: '',
    scalability_needs: '',
    operational_excellence: '',
    
    // Enhanced inputs for better recommendations
    security_requirements: '',
    compliance_needs: '',
    data_sensitivity: '',
    geographic_scope: '',
    business_criticality: '',
    current_pain_points: '',
    budget_range: '',
    team_expertise: '',
    deployment_preference: '',
    integration_requirements: '',
    backup_recovery_rpo: '',
    backup_recovery_rto: '',
    monitoring_requirements: '',
    auto_scaling_triggers: ''
  });

  const [errors, setErrors] = useState({});

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    
    // Clear error when user starts typing
    if (errors[name]) {
      setErrors(prev => ({
        ...prev,
        [name]: ''
      }));
    }
  };

  const validateForm = () => {
    const newErrors = {};
    
    // Basic required fields
    if (!formData.workload_type) newErrors.workload_type = 'Workload type is required';
    if (!formData.tps || formData.tps <= 0) newErrors.tps = 'Valid TPS is required';
    if (!formData.traffic_pattern) newErrors.traffic_pattern = 'Traffic pattern is required';
    if (!formData.availability_sla) newErrors.availability_sla = 'Availability SLA is required';
    if (!formData.latency_requirements) newErrors.latency_requirements = 'Latency requirements are required';
    if (!formData.scalability_needs) newErrors.scalability_needs = 'Scalability needs are required';
    if (!formData.operational_excellence) newErrors.operational_excellence = 'Operational excellence level is required';
    
    // Enhanced required fields for better assessment
    if (!formData.security_requirements) newErrors.security_requirements = 'Security requirements are required';
    if (!formData.data_sensitivity) newErrors.data_sensitivity = 'Data sensitivity level is required';
    if (!formData.business_criticality) newErrors.business_criticality = 'Business criticality is required';
    if (!formData.budget_range) newErrors.budget_range = 'Budget range is required';
    if (!formData.team_expertise) newErrors.team_expertise = 'Team expertise level is required';
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!validateForm()) return;

    setIsLoading(true);

    try {
      const submitData = new FormData();
      submitData.append('file_path', uploadedImage.file_path);
      
      Object.keys(formData).forEach(key => {
        submitData.append(key, formData[key]);
      });

      const response = await axios.post('http://localhost:8000/analyze', submitData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      onSubmit(response.data);
    } catch (error) {
      console.error('Assessment error:', error);
      let errorMessage = 'Failed to generate assessment. Please try again.';
      if (error.response && error.response.data && error.response.data.detail) {
        errorMessage = error.response.data.detail;
      }
      alert(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="max-w-6xl mx-auto">
      {/* Header */}
      <div className="text-center mb-8">
        <h2 className="text-3xl font-bold text-aws-blue mb-4">
          Cloud Architecture Assessment
        </h2>
        <p className="text-gray-600 text-lg">
          Complete this form to receive comprehensive architectural recommendations
        </p>
      </div>

      {/* Cloud Provider Selection */}
      <div className="card mb-6">
        <h3 className="text-xl font-semibold text-aws-blue mb-4 flex items-center">
          <span className="bg-aws-blue text-white rounded-full w-8 h-8 flex items-center justify-center text-sm mr-3">1</span>
          Cloud Provider
        </h3>
        <div className="grid gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Primary Cloud Provider *
            </label>
            <select
              name="cloud_provider"
              value={formData.cloud_provider}
              onChange={handleInputChange}
              className="input-field"
            >
              <option value="auto">Auto-detect from diagram</option>
              <option value="aws">Amazon Web Services (AWS)</option>
              <option value="azure">Microsoft Azure</option>
              <option value="gcp">Google Cloud Platform (GCP)</option>
              <option value="multi">Multi-Cloud</option>
              <option value="other">Other/On-Premises</option>
            </select>
            <p className="text-sm text-gray-500 mt-1">
              Select your primary cloud provider or let us auto-detect from your diagram
            </p>
          </div>
        </div>
      </div>

      <div className="grid lg:grid-cols-3 gap-8">
        {/* Form Section */}
        <div className="lg:col-span-2">
          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Basic Architecture Information */}
            <div className="card">
              <h3 className="text-xl font-semibold text-aws-blue mb-4 flex items-center">
                <span className="bg-aws-blue text-white rounded-full w-8 h-8 flex items-center justify-center text-sm mr-3">2</span>
                Basic Information
              </h3>
              
              <div className="grid md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Workload Type *
                  </label>
                  <select
                    name="workload_type"
                    value={formData.workload_type}
                    onChange={handleInputChange}
                    className={`select-field ${errors.workload_type ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select workload type</option>
                    <option value="Web Application">Web Application</option>
                    <option value="ML Pipeline">ML Pipeline</option>
                    <option value="Batch Job">Batch Job</option>
                    <option value="API Service">API Service</option>
                    <option value="Data Warehouse">Data Warehouse</option>
                    <option value="IoT Application">IoT Application</option>
                  </select>
                  {errors.workload_type && <p className="text-red-500 text-sm mt-1">{errors.workload_type}</p>}
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Traffic Pattern *
                  </label>
                  <select
                    name="traffic_pattern"
                    value={formData.traffic_pattern}
                    onChange={handleInputChange}
                    className={`select-field ${errors.traffic_pattern ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select traffic pattern</option>
                    <option value="Steady">Steady</option>
                    <option value="Bursty">Bursty</option>
                    <option value="Seasonal">Seasonal</option>
                    <option value="Unpredictable">Unpredictable</option>
                  </select>
                  {errors.traffic_pattern && <p className="text-red-500 text-sm mt-1">{errors.traffic_pattern}</p>}
                </div>
              </div>
            </div>

            {/* Performance Requirements */}
            <div className="card">
              <h3 className="text-xl font-semibold text-aws-blue mb-6">Performance Requirements</h3>
              
              <div className="grid md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    TPS (Transactions Per Second) *
                  </label>
                  <input
                    type="number"
                    name="tps"
                    value={formData.tps}
                    onChange={handleInputChange}
                    placeholder="e.g., 5000"
                    className={`input-field ${errors.tps ? 'border-red-500' : ''}`}
                  />
                  {errors.tps && <p className="text-red-500 text-sm mt-1">{errors.tps}</p>}
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Latency Requirements *
                  </label>
                  <select
                    name="latency_requirements"
                    value={formData.latency_requirements}
                    onChange={handleInputChange}
                    className={`select-field ${errors.latency_requirements ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select latency requirement</option>
                    <option value="Real-time (<100ms)">Real-time (&lt;100ms)</option>
                    <option value="Near real-time (<1s)">Near real-time (&lt;1s)</option>
                    <option value="Moderate (<5s)">Moderate (&lt;5s)</option>
                    <option value="Batch (>5s)">Batch (&gt;5s)</option>
                  </select>
                  {errors.latency_requirements && <p className="text-red-500 text-sm mt-1">{errors.latency_requirements}</p>}
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Availability SLA *
                  </label>
                  <select
                    name="availability_sla"
                    value={formData.availability_sla}
                    onChange={handleInputChange}
                    className={`select-field ${errors.availability_sla ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select availability SLA</option>
                    <option value="99.99%">99.99%</option>
                    <option value="99.9%">99.9%</option>
                    <option value="99%">99%</option>
                    <option value="95%">95%</option>
                  </select>
                  {errors.availability_sla && <p className="text-red-500 text-sm mt-1">{errors.availability_sla}</p>}
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Scalability Needs *
                  </label>
                  <select
                    name="scalability_needs"
                    value={formData.scalability_needs}
                    onChange={handleInputChange}
                    className={`select-field ${errors.scalability_needs ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select scalability needs</option>
                    <option value="Horizontal">Horizontal</option>
                    <option value="Vertical">Vertical</option>
                    <option value="Auto-scaling">Auto-scaling</option>
                    <option value="Manual">Manual</option>
                  </select>
                  {errors.scalability_needs && <p className="text-red-500 text-sm mt-1">{errors.scalability_needs}</p>}
                </div>
              </div>
            </div>

            {/* Operational Requirements */}
            <div className="card">
              <h3 className="text-xl font-semibold text-aws-blue mb-6">Operational & Cost Requirements</h3>
              
              <div className="space-y-6">
                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Cost Constraints
                  </label>
                  <textarea
                    name="cost_constraints"
                    value={formData.cost_constraints}
                    onChange={handleInputChange}
                    placeholder="e.g., Tight budget, need cost optimization..."
                    rows="3"
                    className="input-field"
                  />
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Operational Excellence Level *
                  </label>
                  <select
                    name="operational_excellence"
                    value={formData.operational_excellence}
                    onChange={handleInputChange}
                    className={`select-field ${errors.operational_excellence ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select operational excellence level</option>
                    <option value="Basic">Basic</option>
                    <option value="Standard">Standard</option>
                    <option value="High">High</option>
                    <option value="Excellent">Excellent</option>
                  </select>
                  {errors.operational_excellence && <p className="text-red-500 text-sm mt-1">{errors.operational_excellence}</p>}
                </div>
              </div>
            </div>

            {/* Security & Compliance */}
            <div className="card">
              <h3 className="text-xl font-semibold text-aws-blue mb-4 flex items-center">
                <span className="bg-aws-blue text-white rounded-full w-8 h-8 flex items-center justify-center text-sm mr-3">3</span>
                Security & Compliance
              </h3>
              
              <div className="grid md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Security Requirements *
                  </label>
                  <select
                    name="security_requirements"
                    value={formData.security_requirements}
                    onChange={handleInputChange}
                    className={`select-field ${errors.security_requirements ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select security level</option>
                    <option value="Basic">Basic (Standard practices)</option>
                    <option value="Enhanced">Enhanced (Industry standards)</option>
                    <option value="High">High (Regulated industry)</option>
                    <option value="Maximum">Maximum (Government/Financial)</option>
                  </select>
                  {errors.security_requirements && <p className="text-red-500 text-sm mt-1">{errors.security_requirements}</p>}
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Data Sensitivity *
                  </label>
                  <select
                    name="data_sensitivity"
                    value={formData.data_sensitivity}
                    onChange={handleInputChange}
                    className={`select-field ${errors.data_sensitivity ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select data sensitivity</option>
                    <option value="Public">Public (No restrictions)</option>
                    <option value="Internal">Internal (Company confidential)</option>
                    <option value="Sensitive">Sensitive (Customer data)</option>
                    <option value="Highly Sensitive">Highly Sensitive (PII/PHI)</option>
                  </select>
                  {errors.data_sensitivity && <p className="text-red-500 text-sm mt-1">{errors.data_sensitivity}</p>}
                </div>

                <div className="md:col-span-2">
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Compliance Requirements
                  </label>
                  <select
                    name="compliance_needs"
                    value={formData.compliance_needs}
                    onChange={handleInputChange}
                    className="select-field"
                  >
                    <option value="">Select compliance requirements</option>
                    <option value="None">None</option>
                    <option value="SOC2">SOC 2</option>
                    <option value="HIPAA">HIPAA</option>
                    <option value="PCI-DSS">PCI-DSS</option>
                    <option value="GDPR">GDPR</option>
                    <option value="Multiple">Multiple standards</option>
                  </select>
                </div>
              </div>
            </div>

            {/* Business Context */}
            <div className="card">
              <h3 className="text-xl font-semibold text-aws-blue mb-4 flex items-center">
                <span className="bg-aws-blue text-white rounded-full w-8 h-8 flex items-center justify-center text-sm mr-3">4</span>
                Business Context
              </h3>
              
              <div className="grid md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Business Criticality *
                  </label>
                  <select
                    name="business_criticality"
                    value={formData.business_criticality}
                    onChange={handleInputChange}
                    className={`select-field ${errors.business_criticality ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select criticality level</option>
                    <option value="Low">Low (Development/Testing)</option>
                    <option value="Medium">Medium (Internal tools)</option>
                    <option value="High">High (Customer-facing)</option>
                    <option value="Mission Critical">Mission Critical (Core business)</option>
                  </select>
                  {errors.business_criticality && <p className="text-red-500 text-sm mt-1">{errors.business_criticality}</p>}
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Geographic Scope
                  </label>
                  <select
                    name="geographic_scope"
                    value={formData.geographic_scope}
                    onChange={handleInputChange}
                    className="select-field"
                  >
                    <option value="">Select geographic scope</option>
                    <option value="Single Region">Single Region</option>
                    <option value="Multi-Region">Multi-Region</option>
                    <option value="Global">Global</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Budget Range *
                  </label>
                  <select
                    name="budget_range"
                    value={formData.budget_range}
                    onChange={handleInputChange}
                    className={`select-field ${errors.budget_range ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select budget range</option>
                    <option value="Minimal">Minimal (&lt;$1K/month)</option>
                    <option value="Small">Small ($1K-$5K/month)</option>
                    <option value="Medium">Medium ($5K-$20K/month)</option>
                    <option value="Large">Large ($20K-$100K/month)</option>
                    <option value="Enterprise">Enterprise (&gt;$100K/month)</option>
                  </select>
                  {errors.budget_range && <p className="text-red-500 text-sm mt-1">{errors.budget_range}</p>}
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Team Expertise *
                  </label>
                  <select
                    name="team_expertise"
                    value={formData.team_expertise}
                    onChange={handleInputChange}
                    className={`select-field ${errors.team_expertise ? 'border-red-500' : ''}`}
                  >
                    <option value="">Select team expertise</option>
                    <option value="Beginner">Beginner (New to AWS)</option>
                    <option value="Intermediate">Intermediate (Some AWS experience)</option>
                    <option value="Advanced">Advanced (AWS certified)</option>
                    <option value="Expert">Expert (AWS architects)</option>
                  </select>
                  {errors.team_expertise && <p className="text-red-500 text-sm mt-1">{errors.team_expertise}</p>}
                </div>
              </div>

              <div className="mt-6">
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  Current Pain Points
                </label>
                <textarea
                  name="current_pain_points"
                  value={formData.current_pain_points}
                  onChange={handleInputChange}
                  placeholder="e.g., High costs, poor performance, reliability issues, security concerns..."
                  rows="3"
                  className="input-field"
                />
              </div>
            </div>

            {/* Technical Constraints */}
            <div className="card">
              <h3 className="text-xl font-semibold text-aws-blue mb-4 flex items-center">
                <span className="bg-aws-blue text-white rounded-full w-8 h-8 flex items-center justify-center text-sm mr-3">5</span>
                Technical Constraints
              </h3>
              
              <div className="grid md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Deployment Preference
                  </label>
                  <select
                    name="deployment_preference"
                    value={formData.deployment_preference}
                    onChange={handleInputChange}
                    className="select-field"
                  >
                    <option value="">Select deployment preference</option>
                    <option value="Serverless">Serverless (Lambda, Fargate)</option>
                    <option value="Containers">Containers (ECS, EKS)</option>
                    <option value="Virtual Machines">Virtual Machines (EC2)</option>
                    <option value="Mixed">Mixed approach</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Monitoring Requirements
                  </label>
                  <select
                    name="monitoring_requirements"
                    value={formData.monitoring_requirements}
                    onChange={handleInputChange}
                    className="select-field"
                  >
                    <option value="">Select monitoring level</option>
                    <option value="Basic">Basic (CloudWatch metrics)</option>
                    <option value="Enhanced">Enhanced (Custom metrics)</option>
                    <option value="Advanced">Advanced (APM, tracing)</option>
                    <option value="Enterprise">Enterprise (Full observability)</option>
                  </select>
                </div>

                <div className="md:col-span-2">
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Integration Requirements
                  </label>
                  <textarea
                    name="integration_requirements"
                    value={formData.integration_requirements}
                    onChange={handleInputChange}
                    placeholder="e.g., Must integrate with Salesforce, SAP, existing databases..."
                    rows="2"
                    className="input-field"
                  />
                </div>
              </div>
            </div>

            {/* Disaster Recovery & Backup */}
            <div className="card">
              <h3 className="text-xl font-semibold text-aws-blue mb-4 flex items-center">
                <span className="bg-aws-blue text-white rounded-full w-8 h-8 flex items-center justify-center text-sm mr-3">6</span>
                Disaster Recovery & Backup
              </h3>
              
              <div className="grid md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Recovery Point Objective (RPO)
                  </label>
                  <select
                    name="backup_recovery_rpo"
                    value={formData.backup_recovery_rpo}
                    onChange={handleInputChange}
                    className="select-field"
                  >
                    <option value="">Select RPO requirement</option>
                    <option value="Real-time">Real-time (0 data loss)</option>
                    <option value="1 hour">1 hour</option>
                    <option value="4 hours">4 hours</option>
                    <option value="24 hours">24 hours</option>
                    <option value="Weekly">Weekly</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 mb-2">
                    Recovery Time Objective (RTO)
                  </label>
                  <select
                    name="backup_recovery_rto"
                    value={formData.backup_recovery_rto}
                    onChange={handleInputChange}
                    className="select-field"
                  >
                    <option value="">Select RTO requirement</option>
                    <option value="Immediate">Immediate (&lt;5 min)</option>
                    <option value="15 minutes">15 minutes</option>
                    <option value="1 hour">1 hour</option>
                    <option value="4 hours">4 hours</option>
                    <option value="24 hours">24 hours</option>
                  </select>
                </div>
              </div>
            </div>

            {/* Submit Buttons */}
            <div className="flex justify-between pt-6">
              <button
                type="button"
                onClick={onBack}
                className="btn-secondary flex items-center space-x-2"
              >
                <ArrowLeft className="h-5 w-5" />
                <span>Back to Upload</span>
              </button>
              
              <button
                type="submit"
                className="btn-primary flex items-center space-x-2"
              >
                <Send className="h-5 w-5" />
                <span>Generate Assessment</span>
              </button>
            </div>
          </form>
        </div>

        {/* Sidebar */}
        <div className="space-y-6">
          {/* Uploaded Image Preview */}
          <div className="card">
            <h4 className="text-lg font-semibold text-aws-blue mb-4 flex items-center">
              <Eye className="h-5 w-5 mr-2" />
              Uploaded Diagram
            </h4>
            {uploadedImage?.previewUrl && (
              <div className="space-y-3">
                <img
                  src={uploadedImage.previewUrl}
                  alt="Architecture diagram"
                  className="w-full rounded-lg border border-gray-200"
                />
                <p className="text-sm text-gray-600">{uploadedImage.filename}</p>
              </div>
            )}
          </div>

          {/* Detected Services */}
          <div className="card">
            <h4 className="text-lg font-semibold text-aws-blue mb-4 flex items-center">
              <CheckCircle className="h-5 w-5 mr-2" />
              Detected Services
            </h4>
            {detectedServices && detectedServices.length > 0 ? (
              <div className="space-y-2">
                {detectedServices.map((service, index) => (
                  <div key={index} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                    <div>
                      <div className="font-medium text-gray-900">{service.service_name}</div>
                      <div className="text-sm text-gray-500">{service.category}</div>
                    </div>
                    <div className="text-sm font-medium text-aws-orange">
                      {Math.round(service.confidence * 100)}%
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-gray-500 text-sm">No services detected yet</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default AssessmentForm; 