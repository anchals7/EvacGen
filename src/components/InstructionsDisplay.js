import React from 'react';

const InstructionsDisplay = ({ instructions }) => {
  if (!instructions) return null;

  // Format instructions - handle both plain text and formatted text
  const formatInstructions = (text) => {
    // Split by newlines and format
    const lines = text.split('\n').filter(line => line.trim());
    return lines.map((line, index) => {
      // Check if line is already numbered
      if (/^\d+\./.test(line.trim())) {
        return <p key={index} className="instruction-line">{line}</p>;
      }
      return <p key={index} className="instruction-line">{line}</p>;
    });
  };

  return (
    <div className="instructions-display">
      <h3>Complete Evacuation Instructions</h3>
      <div className="instructions-box">
        {formatInstructions(instructions)}
      </div>
    </div>
  );
};

export default InstructionsDisplay;

