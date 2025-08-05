import React, { useState } from 'react';
import './index.css';
import Header from './components/Header';
import ImageUpload from './components/ImageUpload';
import AssessmentForm from './components/AssessmentForm';
import Results from './components/Results';
import LoadingSpinner from './components/LoadingSpinner';

function App() {
  const [currentStep, setCurrentStep] = useState(1);
  const [uploadedImage, setUploadedImage] = useState(null);
  const [detectedServices, setDetectedServices] = useState([]);
  const [assessmentResults, setAssessmentResults] = useState(null);
  const [isLoading, setIsLoading] = useState(false);

  const handleImageUpload = (imageData, services) => {
    console.log('handleImageUpload called with:', { imageData, services });
    setUploadedImage(imageData);
    setDetectedServices(services);
    setCurrentStep(2);
  };

  const handleAssessmentSubmit = (results) => {
    setAssessmentResults(results);
    setCurrentStep(3);
  };

  const handleStartOver = () => {
    setCurrentStep(1);
    setUploadedImage(null);
    setDetectedServices([]);
    setAssessmentResults(null);
  };

  const renderCurrentStep = () => {
    if (isLoading) {
      return <LoadingSpinner />;
    }

    switch (currentStep) {
      case 1:
        return (
          <ImageUpload 
            onImageUpload={handleImageUpload}
            setIsLoading={setIsLoading}
          />
        );
      case 2:
        return (
          <AssessmentForm
            uploadedImage={uploadedImage}
            detectedServices={detectedServices}
            onSubmit={handleAssessmentSubmit}
            onBack={() => setCurrentStep(1)}
            setIsLoading={setIsLoading}
          />
        );
      case 3:
        return (
          <Results
            results={assessmentResults}
            onStartOver={handleStartOver}
          />
        );
      default:
        return null;
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <Header currentStep={currentStep} />
      
      <main className="container mx-auto px-4 py-8">
        <div className="max-w-6xl mx-auto">
          {/* Progress Indicator */}
          <div className="mb-8">
            <div className="flex items-center justify-center space-x-8">
              <div className={`flex items-center ${currentStep >= 1 ? 'text-aws-orange' : 'text-gray-400'}`}>
                <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-bold ${
                  currentStep >= 1 ? 'bg-aws-orange text-white' : 'bg-gray-300 text-gray-600'
                }`}>
                  1
                </div>
                <span className="ml-2 font-medium">Upload Diagram</span>
              </div>
              
              <div className={`h-0.5 w-16 ${currentStep >= 2 ? 'bg-aws-orange' : 'bg-gray-300'}`}></div>
              
              <div className={`flex items-center ${currentStep >= 2 ? 'text-aws-orange' : 'text-gray-400'}`}>
                <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-bold ${
                  currentStep >= 2 ? 'bg-aws-orange text-white' : 'bg-gray-300 text-gray-600'
                }`}>
                  2
                </div>
                <span className="ml-2 font-medium">Assessment Form</span>
              </div>
              
              <div className={`h-0.5 w-16 ${currentStep >= 3 ? 'bg-aws-orange' : 'bg-gray-300'}`}></div>
              
              <div className={`flex items-center ${currentStep >= 3 ? 'text-aws-orange' : 'text-gray-400'}`}>
                <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-bold ${
                  currentStep >= 3 ? 'bg-aws-orange text-white' : 'bg-gray-300 text-gray-600'
                }`}>
                  3
                </div>
                <span className="ml-2 font-medium">Results</span>
              </div>
            </div>
          </div>

          {/* Main Content */}
          {renderCurrentStep()}
        </div>
      </main>
    </div>
  );
}

export default App; 