import React from 'react';

const Header = () => {
  return (
    <header className="bg-white shadow-lg border-b-4 border-aws-orange">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center py-6">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <h1 className="text-2xl font-bold text-aws-blue">
                Cloud Architecture Assessment Tool
              </h1>
            </div>
          </div>
          <div className="hidden md:block">
            <div className="ml-10 flex items-baseline space-x-4">
              <span className="text-gray-600 text-sm">
                Multi-Cloud Architecture Analysis
              </span>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header; 