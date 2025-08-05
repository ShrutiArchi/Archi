import React, { useState, useEffect } from 'react';
import { 
  RefreshCw, 
  Download, 
  AlertTriangle, 
  CheckCircle, 
  TrendingUp, 
  DollarSign,
  Shield,
  Zap,
  Settings,
  ChevronDown,
  FileText,
  File
} from 'lucide-react';
import jsPDF from 'jspdf';
import 'jspdf-autotable';

const Results = ({ results, onStartOver }) => {
  const [showDownloadMenu, setShowDownloadMenu] = useState(false);

  // Close dropdown when clicking outside
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (!event.target.closest('.download-menu-container')) {
        setShowDownloadMenu(false);
      }
    };

    document.addEventListener('mousedown', handleClickOutside);
    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, []);

  if (!results) return null;

  const downloadJSON = () => {
    const dataStr = JSON.stringify(results, null, 2);
    const dataUri = 'data:application/json;charset=utf-8,'+ encodeURIComponent(dataStr);
    
    const exportFileDefaultName = `aws-assessment-${new Date().toISOString().split('T')[0]}.json`;
    
    const linkElement = document.createElement('a');
    linkElement.setAttribute('href', dataUri);
    linkElement.setAttribute('download', exportFileDefaultName);
    linkElement.click();
    setShowDownloadMenu(false);
  };

  const downloadPDF = () => {
    try {
      console.log('🔄 Starting robust PDF generation...');
      
      const doc = new jsPDF();
      const date = new Date().toLocaleDateString();
      let yPos = 30;
      const margin = 20;
      const pageWidth = 210;
      const contentWidth = pageWidth - (margin * 2);
      
      // Helper function to check if we need a new page
      const checkNewPage = (additionalHeight = 20) => {
        if (yPos + additionalHeight > 270) {
          doc.addPage();
          yPos = 30;
          return true;
        }
        return false;
      };
      
      // Helper function to add text with automatic wrapping
      const addText = (text, fontSize = 10, color = [0, 0, 0]) => {
        doc.setFontSize(fontSize);
        doc.setTextColor(...color);
        const lines = doc.splitTextToSize(text, contentWidth);
        checkNewPage(lines.length * 5);
        doc.text(lines, margin, yPos);
        yPos += lines.length * 5 + 3;
      };
      
      // Header
      addText('AWS ARCHITECTURE ASSESSMENT REPORT', 18, [232, 121, 49]);
      addText(`Generated on: ${date}`, 12, [100, 100, 100]);
      yPos += 10;
      
      // Overall Score
      addText('OVERALL SCORE', 16, [40, 44, 52]);
      const score = results.overall_score || 0;
      const scoreColor = score >= 80 ? [34, 197, 94] : score >= 60 ? [251, 191, 36] : [239, 68, 68];
      addText(`${score}/100`, 24, scoreColor);
      yPos += 10;
      
      // Summary
      addText('EXECUTIVE SUMMARY', 14, [40, 44, 52]);
      const summary = results.summary || 'Assessment completed with detailed analysis and recommendations.';
      addText(summary, 10, [60, 60, 60]);
      yPos += 10;
      
      // Detected Services
      addText('DETECTED AWS SERVICES', 14, [40, 44, 52]);
      if (results.detected_services && results.detected_services.length > 0) {
        results.detected_services.forEach((service, index) => {
          const serviceName = service.service_name || 'Unknown Service';
          const confidence = Math.round((service.confidence || 0) * 100);
          const category = service.category || 'Unknown';
          addText(`${index + 1}. ${serviceName} (${category}) - ${confidence}% confidence`, 10);
        });
      } else {
        addText('No services detected in the uploaded diagram.', 10, [100, 100, 100]);
      }
      yPos += 10;
      
      // Well-Architected Pillars
      addText('WELL-ARCHITECTED FRAMEWORK ASSESSMENT', 14, [40, 44, 52]);
      if (results.pillar_scores && results.pillar_scores.length > 0) {
        results.pillar_scores.forEach((pillar, index) => {
          checkNewPage(30);
          
          // Pillar header
          const pillarName = pillar.name || `Pillar ${index + 1}`;
          const pillarScore = pillar.score || 0;
          const pillarMax = pillar.max_score || 100;
          addText(`${pillarName}: ${pillarScore}/${pillarMax}`, 12, [232, 121, 49]);
          
          // Issues
          if (pillar.detected_issues && pillar.detected_issues.length > 0) {
            addText('Issues:', 11, [220, 38, 38]);
            pillar.detected_issues.forEach((issue, issueIndex) => {
              addText(`• ${issue}`, 9, [60, 60, 60]);
            });
          }
          
          // Recommendations
          if (pillar.recommendations && pillar.recommendations.length > 0) {
            addText('Recommendations:', 11, [34, 197, 94]);
            pillar.recommendations.forEach((rec, recIndex) => {
              addText(`• ${rec}`, 9, [60, 60, 60]);
            });
          }
          
          yPos += 5;
        });
      }
      
      // Critical Recommendations
      checkNewPage(40);
      addText('CRITICAL RECOMMENDATIONS', 14, [40, 44, 52]);
      if (results.critical_recommendations && results.critical_recommendations.length > 0) {
        results.critical_recommendations.forEach((rec, index) => {
          addText(`${index + 1}. ${rec}`, 10, [220, 38, 38]);
        });
      } else {
        addText('No critical recommendations at this time.', 10, [100, 100, 100]);
      }
      yPos += 10;
      
      // Impact Assessment
      addText('IMPACT ASSESSMENT', 14, [40, 44, 52]);
      
      addText('Cost Impact:', 12, [232, 121, 49]);
      const costImpact = results.estimated_cost_impact || 'Cost impact analysis not available.';
      addText(costImpact, 10, [60, 60, 60]);
      
      addText('Performance Impact:', 12, [232, 121, 49]);
      const perfImpact = results.performance_impact || 'Performance impact analysis not available.';
      addText(perfImpact, 10, [60, 60, 60]);
      
      // Footer on all pages
      const pageCount = doc.internal.getNumberOfPages();
      for (let i = 1; i <= pageCount; i++) {
        doc.setPage(i);
        doc.setFontSize(8);
        doc.setTextColor(150, 150, 150);
        doc.text(`Page ${i} of ${pageCount}`, margin, 290);
        doc.text('AWS Well-Architected Assessment Tool', pageWidth - margin - 60, 290);
      }
      
      // Save
      const filename = `aws-assessment-${new Date().toISOString().split('T')[0]}.pdf`;
      doc.save(filename);
      setShowDownloadMenu(false);
      console.log('✅ Robust PDF generated successfully');
      
    } catch (error) {
      console.error('❌ PDF generation failed:', error);
      console.error('Error details:', {
        message: error.message,
        stack: error.stack,
        name: error.name
      });
      
      // Try the simple fallback
      try {
        console.log('🔄 Attempting simple fallback PDF...');
        downloadSimplePDF();
      } catch (fallbackError) {
        console.error('❌ Fallback PDF also failed:', fallbackError);
        alert('PDF generation failed. Please download as JSON or CSV format instead.');
        setShowDownloadMenu(false);
      }
    }
  };

  const downloadSimplePDF = () => {
    try {
      console.log('🔄 Starting simple PDF generation...');
      
      const doc = new jsPDF();
      const date = new Date().toLocaleDateString();
      
      // Header
      doc.setFontSize(20);
      doc.text('AWS Architecture Assessment Report', 20, 25);
      
      doc.setFontSize(12);
      doc.text(`Generated on ${date}`, 20, 35);
      
      // Overall Score
      doc.setFontSize(16);
      doc.text('Overall Score', 20, 55);
      doc.setFontSize(24);
      doc.text(`${results.overall_score || 0}/100`, 20, 70);
      
      // Summary
      doc.setFontSize(14);
      doc.text('Summary', 20, 90);
      doc.setFontSize(10);
      const summary = results.summary || 'No summary available';
      const summaryLines = doc.splitTextToSize(summary, 170);
      doc.text(summaryLines, 20, 100);
      
      let yPos = 120;
      
      // Services
      if (results.detected_services && results.detected_services.length > 0) {
        doc.setFontSize(14);
        doc.text('Detected Services', 20, yPos);
        yPos += 10;
        
        results.detected_services.forEach((service, index) => {
          doc.setFontSize(10);
          doc.text(`• ${service.service_name || 'Unknown'} (${Math.round((service.confidence || 0) * 100)}%)`, 25, yPos);
          yPos += 7;
        });
      }
      
      // Save
      const filename = `aws-assessment-simple-${new Date().toISOString().split('T')[0]}.pdf`;
      doc.save(filename);
      setShowDownloadMenu(false);
      console.log('✅ Simple PDF generated successfully');
      
    } catch (error) {
      console.error('❌ Simple PDF generation also failed:', error);
      alert('PDF generation failed. Please download as JSON or CSV format instead.');
      setShowDownloadMenu(false);
    }
  };

  const downloadCSV = () => {
    const csvContent = [
      ['Metric', 'Value'],
      ['Overall Score', `${results.overall_score}/100`],
      ['Assessment Date', new Date().toLocaleDateString()],
      [''],
      ['Pillar Scores', ''],
      ...results.pillar_scores.map(pillar => [pillar.name, `${pillar.score}/${pillar.max_score}`]),
      [''],
      ['Detected Services', ''],
      ...results.detected_services.map(service => [service.service_name, `${Math.round(service.confidence * 100)}% confidence`]),
      [''],
      ['Critical Recommendations', ''],
      ...results.critical_recommendations.map((rec, index) => [`${index + 1}`, rec])
    ].map(row => row.map(cell => `"${cell}"`).join(',')).join('\n');
    
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    const url = URL.createObjectURL(blob);
    link.setAttribute('href', url);
    link.setAttribute('download', `aws-assessment-${new Date().toISOString().split('T')[0]}.csv`);
    link.click();
    setShowDownloadMenu(false);
  };

  const getPillarIcon = (pillarName) => {
    switch (pillarName) {
      case 'Operational Excellence':
        return <Settings className="h-6 w-6" />;
      case 'Reliability':
        return <Shield className="h-6 w-6" />;
      case 'Performance Efficiency':
        return <Zap className="h-6 w-6" />;
      case 'Cost Optimization':
        return <DollarSign className="h-6 w-6" />;
      default:
        return <CheckCircle className="h-6 w-6" />;
    }
  };

  const getScoreColor = (score) => {
    if (score >= 80) return 'text-green-600 bg-green-100';
    if (score >= 60) return 'text-yellow-600 bg-yellow-100';
    return 'text-red-600 bg-red-100';
  };

  const getScoreBorder = (score) => {
    if (score >= 80) return 'border-green-500';
    if (score >= 60) return 'border-yellow-500';
    return 'border-red-500';
  };

  return (
    <div className="max-w-6xl mx-auto">
      {/* Header */}
      <div className="text-center mb-8">
        <h2 className="text-3xl font-bold text-aws-blue mb-4">
          AWS Architecture Assessment Results
        </h2>
        <p className="text-gray-600 text-lg">
          Comprehensive analysis based on AWS Well-Architected Framework
        </p>
      </div>

      {/* Overall Score */}
      <div className="card mb-8">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-2xl font-bold text-aws-blue mb-2">Overall Architecture Score</h3>
            <p className="text-gray-600">{results.summary}</p>
          </div>
          <div className={`text-center p-6 rounded-full border-4 ${getScoreBorder(results.overall_score)}`}>
            <div className={`text-4xl font-bold ${getScoreColor(results.overall_score).split(' ')[0]}`}>
              {results.overall_score}
            </div>
            <div className="text-sm text-gray-500 font-medium">out of 100</div>
          </div>
        </div>
      </div>

      {/* Detected Services */}
      <div className="card mb-8">
        <h3 className="text-xl font-semibold text-aws-blue mb-6 flex items-center">
          <CheckCircle className="h-6 w-6 mr-2" />
          Detected AWS Services
        </h3>
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
          {results.detected_services.map((service, index) => (
            <div key={index} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
              <div>
                <div className="font-semibold text-gray-900">{service.service_name}</div>
                <div className="text-sm text-gray-500">{service.category}</div>
              </div>
              <div className="text-sm font-medium text-aws-orange">
                {Math.round(service.confidence * 100)}%
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Critical Recommendations */}
      {results.critical_recommendations.length > 0 && (
        <div className="card mb-8 border-red-200 bg-red-50">
          <h3 className="text-xl font-semibold text-red-700 mb-6 flex items-center">
            <AlertTriangle className="h-6 w-6 mr-2" />
            Critical Recommendations
          </h3>
          <div className="space-y-3">
            {results.critical_recommendations.map((rec, index) => (
              <div key={index} className="flex items-start space-x-3 p-4 bg-white rounded-lg border border-red-200">
                <AlertTriangle className="h-5 w-5 text-red-500 mt-0.5 flex-shrink-0" />
                <p className="text-gray-700">{rec}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Pillar Scores */}
      <div className="grid lg:grid-cols-2 gap-6 mb-8">
        {results.pillar_scores.map((pillar, index) => (
          <div key={index} className="card">
            <div className="flex items-center justify-between mb-6">
              <div className="flex items-center space-x-3">
                <div className={`p-2 rounded-lg ${getScoreColor(pillar.score)}`}>
                  {getPillarIcon(pillar.name)}
                </div>
                <div>
                  <h4 className="text-lg font-semibold text-aws-blue">{pillar.name}</h4>
                  <div className="text-sm text-gray-500">{pillar.score}/{pillar.max_score} points</div>
                </div>
              </div>
              <div className={`text-2xl font-bold ${getScoreColor(pillar.score).split(' ')[0]}`}>
                {pillar.score}
              </div>
            </div>

            {/* Progress Bar */}
            <div className="mb-4">
              <div className="bg-gray-200 rounded-full h-2">
                <div 
                  className={`h-2 rounded-full ${
                    pillar.score >= 80 ? 'bg-green-500' : 
                    pillar.score >= 60 ? 'bg-yellow-500' : 'bg-red-500'
                  }`}
                  style={{ width: `${pillar.score}%` }}
                ></div>
              </div>
            </div>

            {/* Issues */}
            {pillar.detected_issues.length > 0 && (
              <div className="mb-4">
                <h5 className="text-sm font-semibold text-red-600 mb-2">Issues Detected:</h5>
                <ul className="space-y-1">
                  {pillar.detected_issues.map((issue, issueIndex) => (
                    <li key={issueIndex} className="text-sm text-red-600 flex items-start">
                      <span className="mr-2">•</span>
                      <span>{issue}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}

            {/* Recommendations */}
            {pillar.recommendations.length > 0 && (
              <div>
                <h5 className="text-sm font-semibold text-aws-blue mb-2">Recommendations:</h5>
                <ul className="space-y-1">
                  {pillar.recommendations.slice(0, 3).map((rec, recIndex) => (
                    <li key={recIndex} className="text-sm text-gray-600 flex items-start">
                      <span className="mr-2">•</span>
                      <span>{rec}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        ))}
      </div>

      {/* Impact Assessment */}
      <div className="grid md:grid-cols-2 gap-6 mb-8">
        <div className="card">
          <h4 className="text-lg font-semibold text-aws-blue mb-4 flex items-center">
            <DollarSign className="h-5 w-5 mr-2" />
            Cost Impact
          </h4>
          <p className="text-gray-600">{results.estimated_cost_impact}</p>
        </div>
        
        <div className="card">
          <h4 className="text-lg font-semibold text-aws-blue mb-4 flex items-center">
            <TrendingUp className="h-5 w-5 mr-2" />
            Performance Impact
          </h4>
          <p className="text-gray-600">{results.performance_impact}</p>
        </div>
      </div>

      {/* Action Buttons */}
      <div className="flex justify-center space-x-4">
        <div className="relative download-menu-container">
          <button
            onClick={() => setShowDownloadMenu(!showDownloadMenu)}
            className="btn-secondary flex items-center space-x-2"
          >
            <Download className="h-5 w-5" />
            <span>Download Report</span>
            <ChevronDown className="h-4 w-4" />
          </button>
          
          {showDownloadMenu && (
            <div className="absolute bottom-full mb-2 left-0 bg-white border border-gray-200 rounded-lg shadow-lg z-10 w-56">
              <button
                onClick={downloadPDF}
                className="w-full px-4 py-3 text-left hover:bg-gray-50 flex items-center space-x-3 rounded-t-lg"
              >
                <FileText className="h-4 w-4 text-red-500" />
                <div>
                  <div className="text-sm font-medium">PDF Report (Full)</div>
                  <div className="text-xs text-gray-500">Complete professional format</div>
                </div>
              </button>
              
              <button
                onClick={downloadSimplePDF}
                className="w-full px-4 py-3 text-left hover:bg-gray-50 flex items-center space-x-3"
              >
                <FileText className="h-4 w-4 text-orange-500" />
                <div>
                  <div className="text-sm font-medium">PDF Report (Simple)</div>
                  <div className="text-xs text-gray-500">Basic format (if full fails)</div>
                </div>
              </button>
              
              <button
                onClick={downloadJSON}
                className="w-full px-4 py-3 text-left hover:bg-gray-50 flex items-center space-x-3"
              >
                <File className="h-4 w-4 text-blue-500" />
                <div>
                  <div className="text-sm font-medium">JSON Data</div>
                  <div className="text-xs text-gray-500">Raw assessment data</div>
                </div>
              </button>
              
              <button
                onClick={downloadCSV}
                className="w-full px-4 py-3 text-left hover:bg-gray-50 flex items-center space-x-3 rounded-b-lg"
              >
                <File className="h-4 w-4 text-green-500" />
                <div>
                  <div className="text-sm font-medium">CSV Export</div>
                  <div className="text-xs text-gray-500">Spreadsheet format</div>
                </div>
              </button>
            </div>
          )}
        </div>
        
        <button
          onClick={onStartOver}
          className="btn-primary flex items-center space-x-2"
        >
          <RefreshCw className="h-5 w-5" />
          <span>New Assessment</span>
        </button>
      </div>
    </div>
  );
};

export default Results; 