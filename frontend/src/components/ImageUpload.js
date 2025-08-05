import React, { useState, useCallback, useEffect } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, Image, CheckCircle, AlertCircle } from 'lucide-react';
import axios from 'axios';

const ImageUpload = ({ onImageUpload, setIsLoading }) => {
  const [uploadedFile, setUploadedFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState(null);
  const [error, setError] = useState(null);
  const [backendStatus, setBackendStatus] = useState('checking');
  const [selectedCloudProvider, setSelectedCloudProvider] = useState('auto');

  // Check backend connectivity on component mount
  useEffect(() => {
    const checkBackend = async () => {
      try {
        await axios.get('http://localhost:8000/health', { timeout: 5000 });
        setBackendStatus('connected');
        console.log('✅ Backend connectivity confirmed');
      } catch (err) {
        setBackendStatus('disconnected');
        setError('Cannot connect to backend server. Please ensure the server is running on port 8000.');
        console.error('❌ Backend connectivity failed:', err);
      }
    };
    
    checkBackend();
  }, []);

  const onDrop = useCallback((acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      setUploadedFile(file);
      setPreviewUrl(URL.createObjectURL(file));
      setError(null);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.png', '.jpg', '.jpeg', '.svg']
    },
    maxFiles: 1,
    maxSize: 10 * 1024 * 1024 // 10MB
  });

  const handleUpload = async () => {
    console.log('🔄 Process Diagram button clicked!');
    console.log('📁 Uploaded file:', uploadedFile);
    console.log('☁️ Selected cloud provider:', selectedCloudProvider);
    
    if (!uploadedFile) {
      console.log('❌ No uploaded file found');
      return;
    }

    console.log('⏳ Starting upload process...');
    setIsLoading(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append('file', uploadedFile);
      formData.append('cloud_provider', selectedCloudProvider);
      console.log('📤 FormData prepared, sending to backend...');

      const response = await axios.post('http://localhost:8000/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
        timeout: 120000, // 2 minutes timeout for OCR processing
      });

      console.log('✅ Upload response received:', response.data);
      console.log('🔍 Detected services:', response.data.detected_services);

      const imageData = {
        filename: response.data.filename,
        file_path: response.data.file_path,
        previewUrl: previewUrl
      };

      console.log('📋 Image data prepared:', imageData);
      console.log('🚀 Calling onImageUpload...');
      onImageUpload(imageData, response.data.detected_services);
      console.log('✅ Upload process completed successfully!');
    } catch (err) {
      console.error('❌ Upload error details:', err);
      console.error('❌ Error response:', err.response);
      
      let errorMessage = 'Failed to upload and process image. Please try again.';
      
      if (err.code === 'ECONNABORTED' || err.message.includes('timeout')) {
        errorMessage = 'OCR processing timed out. The image analysis is taking longer than expected. Please try with a smaller or clearer image.';
      } else if (err.response && err.response.data && err.response.data.detail) {
        errorMessage = err.response.data.detail;
      } else if (err.response && err.response.status === 500) {
        errorMessage = 'Server error during image processing. Please check if the image is a valid architecture diagram.';
      } else if (!err.response) {
        errorMessage = 'Cannot connect to the server. Please ensure the backend is running on port 8000.';
      }
      
      setError(errorMessage);
      console.error('Upload error:', err);
    } finally {
      console.log('🔚 Upload process finished, setting loading to false');
      setIsLoading(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto">
      <div className="text-center mb-8">
        <h2 className="text-3xl font-bold text-aws-blue mb-4">
          Upload Cloud Architecture Diagram
        </h2>
        <p className="text-gray-600 text-lg">
          Upload your cloud architecture diagram to begin the assessment
        </p>
        
        {/* Backend Status Indicator */}
        <div className="mt-4 flex items-center justify-center space-x-2">
          {backendStatus === 'checking' && (
            <>
              <div className="w-2 h-2 bg-yellow-500 rounded-full animate-pulse"></div>
              <span className="text-sm text-yellow-600">Checking server connection...</span>
            </>
          )}
          {backendStatus === 'connected' && (
            <>
              <div className="w-2 h-2 bg-green-500 rounded-full"></div>
              <span className="text-sm text-green-600">Server connected ✓</span>
            </>
          )}
          {backendStatus === 'disconnected' && (
            <>
              <div className="w-2 h-2 bg-red-500 rounded-full"></div>
              <span className="text-sm text-red-600">Server disconnected ✗</span>
            </>
          )}
        </div>
      </div>

      {/* Cloud Provider Selection */}
      <div className="card mb-6">
        <h3 className="text-lg font-semibold text-aws-blue mb-3">
          Cloud Provider (Optional)
        </h3>
        <div className="grid md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Select your cloud provider to improve detection accuracy
            </label>
            <select
              value={selectedCloudProvider}
              onChange={(e) => setSelectedCloudProvider(e.target.value)}
              className="input-field"
            >
              <option value="auto">Auto-detect from diagram</option>
              <option value="aws">Amazon Web Services (AWS)</option>
              <option value="azure">Microsoft Azure</option>
              <option value="gcp">Google Cloud Platform (GCP)</option>
              <option value="multi">Multi-Cloud Architecture</option>
              <option value="other">Other/On-Premises</option>
            </select>
          </div>
          <div className="text-sm text-gray-500 flex items-center">
            <div>
              💡 <strong>Tip:</strong> Selecting the correct provider helps our AI better identify services in your diagram.
              If unsure, leave on "Auto-detect" and our system will analyze the diagram.
            </div>
          </div>
        </div>
      </div>

      {/* Upload Area */}
      <div className="card mb-6">
        <div
          {...getRootProps()}
          className={`border-2 border-dashed rounded-xl p-12 text-center cursor-pointer transition-all duration-200 ${
            isDragActive
              ? 'border-aws-orange bg-orange-50'
              : 'border-gray-300 hover:border-aws-orange hover:bg-gray-50'
          }`}
        >
          <input {...getInputProps()} />
          
          {previewUrl ? (
            <div className="space-y-4">
              <CheckCircle className="h-16 w-16 text-green-500 mx-auto" />
              <div>
                <p className="text-lg font-semibold text-green-700">File uploaded successfully!</p>
                <p className="text-gray-600">{uploadedFile.name}</p>
              </div>
              <div className="border rounded-lg overflow-hidden max-w-md mx-auto">
                <img
                  src={previewUrl}
                  alt="Architecture diagram preview"
                  className="w-full h-48 object-cover"
                />
              </div>
            </div>
          ) : (
            <div className="space-y-4">
              <Upload className="h-16 w-16 text-gray-400 mx-auto" />
              <div>
                <p className="text-xl font-semibold text-gray-700">
                  {isDragActive ? 'Drop your diagram here' : 'Upload architecture diagram'}
                </p>
                <p className="text-gray-500 mt-2">
                  Drag & drop your AWS architecture diagram here, or click to browse
                </p>
                <p className="text-sm text-gray-400 mt-2">
                  Supports PNG, JPG, JPEG, SVG (max 10MB)
                </p>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Error Message */}
      {error && (
        <div className="flex items-center space-x-2 text-red-600 bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
          <AlertCircle className="h-5 w-5" />
          <span>{error}</span>
        </div>
      )}

      {/* Action Buttons */}
      <div className="flex justify-center space-x-4">
        {uploadedFile && (
          <>
            <button
              onClick={() => {
                setUploadedFile(null);
                setPreviewUrl(null);
                setError(null);
              }}
              className="btn-secondary"
            >
              Clear
            </button>
            <button
              onClick={handleUpload}
              disabled={backendStatus !== 'connected'}
              className={`btn-primary flex items-center space-x-2 ${backendStatus !== 'connected' ? 'opacity-50 cursor-not-allowed' : ''}`}
            >
              <Image className="h-5 w-5" />
              <span>Process Diagram</span>
            </button>
          </>
        )}
      </div>

      {/* Example Section */}
      <div className="mt-12 card">
        <h3 className="text-xl font-semibold text-aws-blue mb-4">Example Architecture</h3>
        <div className="grid md:grid-cols-2 gap-6">
          <div>
            <p className="text-gray-600 mb-4">
              Our tool analyzes cloud architecture diagrams to detect services and provide
              recommendations based on industry best practices and well-architected frameworks.
            </p>
            <ul className="space-y-2 text-sm text-gray-600">
              <li>• Detects cloud services using advanced OCR technology</li>
              <li>• Supports AWS, Azure, GCP, and multi-cloud architectures</li>
              <li>• Evaluates multiple architectural pillars</li>
              <li>• Provides actionable recommendations and reports</li>
              <li>• Generates professional PDF, JSON, and CSV reports</li>
            </ul>
          </div>
          <div className="bg-gray-100 rounded-lg p-4 text-center">
            <div className="text-gray-500 text-sm mb-2">Example diagram preview</div>
            <div className="bg-white rounded border-2 border-dashed border-gray-300 p-8">
              <div className="text-gray-400">
                <Image className="h-12 w-12 mx-auto mb-2" />
                <p className="text-sm">Your cloud architecture diagram will appear here</p>
                <p className="text-xs mt-1">Supports AWS, Azure, GCP, and hybrid architectures</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ImageUpload; 