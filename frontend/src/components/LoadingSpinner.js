import React from 'react';

const LoadingSpinner = () => {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center">
      <div className="text-center">
        <div className="inline-block animate-spin rounded-full h-16 w-16 border-b-2 border-aws-blue mb-4"></div>
        <h2 className="text-2xl font-semibold text-aws-blue mb-2">Processing Your Architecture</h2>
        <p className="text-gray-600 mb-4">
          🔍 Analyzing your AWS architecture diagram...
        </p>
        <div className="text-sm text-gray-500 space-y-1">
          <p>• Extracting text from diagram with OCR</p>
          <p>• Identifying AWS services</p>
          <p>• Preparing assessment form</p>
        </div>
        <div className="mt-4 text-xs text-gray-400">
          <p>This usually takes 30-60 seconds for OCR processing</p>
          <p>Please be patient while we analyze your diagram...</p>
        </div>
      </div>
    </div>
  );
};

export default LoadingSpinner; 