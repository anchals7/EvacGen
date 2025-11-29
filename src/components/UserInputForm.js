import React, { useState } from 'react';

const UserInputForm = ({ onSubmit, loading, showML }) => {
  const [formData, setFormData] = useState({
    hazard: '',
    severity: 'medium',
    user_context: 'house',
    user_features: {
      preparedness_score: 0.5,
      risk_tolerance: 0.5,
      mobility_score: 0.5
    }
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleFeatureChange = (feature, value) => {
    setFormData(prev => ({
      ...prev,
      user_features: {
        ...prev.user_features,
        [feature]: parseFloat(value)
      }
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <div className="form-section">
      <h2>Generate Evacuation Instructions</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="hazard">Select Hazard Type:</label>
          <select
            id="hazard"
            name="hazard"
            value={formData.hazard}
            onChange={handleChange}
            required
          >
            <option value="">-- Select a hazard --</option>
            <option value="earthquake">Earthquake</option>
            <option value="wildfire">Wildfire</option>
            <option value="flood">Flood</option>
            <option value="hurricane">Hurricane</option>
            <option value="tornado">Tornado</option>
            <option value="winter_storm">Winter Storm</option>
            <option value="extreme_heat">Extreme Heat</option>
            <option value="landslide">Landslide</option>
            <option value="tsunami">Tsunami</option>
            <option value="pandemic">Pandemic</option>
            <option value="power_outage">Power Outage</option>
            <option value="chemical_spill">Chemical Spill</option>
            <option value="volcano">Volcano</option>
            <option value="drought">Drought</option>
            <option value="thunderstorm">Thunderstorm</option>
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="severity">Severity Level:</label>
          <div className="severity-buttons">
            <input
              type="radio"
              id="low"
              name="severity"
              value="low"
              checked={formData.severity === 'low'}
              onChange={handleChange}
            />
            <label htmlFor="low" className="severity-btn severity-low">Low</label>

            <input
              type="radio"
              id="medium"
              name="severity"
              value="medium"
              checked={formData.severity === 'medium'}
              onChange={handleChange}
            />
            <label htmlFor="medium" className="severity-btn severity-medium">Medium</label>

            <input
              type="radio"
              id="high"
              name="severity"
              value="high"
              checked={formData.severity === 'high'}
              onChange={handleChange}
            />
            <label htmlFor="high" className="severity-btn severity-high">High</label>
          </div>
        </div>

        {showML && (
          <>
            <div className="form-group">
              <label htmlFor="user_context">Living Context:</label>
              <select
                id="user_context"
                name="user_context"
                value={formData.user_context}
                onChange={handleChange}
              >
                <option value="apartment">Apartment</option>
                <option value="house">House</option>
                <option value="mobile_home">Mobile Home</option>
              </select>
            </div>

            <div className="form-group">
              <label>Personal Preparedness Profile (Optional):</label>
              <div className="slider-group">
                <label className="slider-label">
                  Preparedness Score: {formData.user_features.preparedness_score.toFixed(2)}
                  <input
                    type="range"
                    min="0"
                    max="1"
                    step="0.01"
                    value={formData.user_features.preparedness_score}
                    onChange={(e) => handleFeatureChange('preparedness_score', e.target.value)}
                  />
                </label>
                <label className="slider-label">
                  Risk Tolerance: {formData.user_features.risk_tolerance.toFixed(2)}
                  <input
                    type="range"
                    min="0"
                    max="1"
                    step="0.01"
                    value={formData.user_features.risk_tolerance}
                    onChange={(e) => handleFeatureChange('risk_tolerance', e.target.value)}
                  />
                </label>
                <label className="slider-label">
                  Mobility Score: {formData.user_features.mobility_score.toFixed(2)}
                  <input
                    type="range"
                    min="0"
                    max="1"
                    step="0.01"
                    value={formData.user_features.mobility_score}
                    onChange={(e) => handleFeatureChange('mobility_score', e.target.value)}
                  />
                </label>
              </div>
            </div>
          </>
        )}

        <button type="submit" className="submit-btn" disabled={loading}>
          {loading ? 'Generating...' : 'Generate Instructions'}
        </button>
      </form>
    </div>
  );
};

export default UserInputForm;

