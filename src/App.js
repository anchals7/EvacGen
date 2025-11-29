import React, { useState } from 'react';
import './App.css';
import UserInputForm from './components/UserInputForm';
import ClusterDisplay from './components/ClusterDisplay';
import RankedActions from './components/RankedActions';
import RiskScore from './components/RiskScore';
import InstructionsDisplay from './components/InstructionsDisplay';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function App() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [results, setResults] = useState(null);
  const [showML, setShowML] = useState(true);

  const handleSubmit = async (formData) => {
    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const endpoint = showML ? '/api/evacuate_ml' : '/api/evacuate';
      
      let response;
      if (showML) {
        // ML endpoint with POST
        response = await fetch(`${API_BASE_URL}${endpoint}?use_llm=true&combine_with_rules=true`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            hazard: formData.hazard,
            severity: formData.severity,
            user_context: formData.user_context || 'house',
            user_features: formData.user_features ? {
              preparedness_score: formData.user_features.preparedness_score,
              risk_tolerance: formData.user_features.risk_tolerance,
              mobility_score: formData.user_features.mobility_score
            } : null
          })
        });
      } else {
        // Rule-based endpoint with GET
        response = await fetch(
          `${API_BASE_URL}${endpoint}?hazard=${encodeURIComponent(formData.hazard)}&severity=${encodeURIComponent(formData.severity)}&use_llm=true`
        );
      }

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to generate instructions');
      }

      const data = await response.json();
      setResults(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setResults(null);
    setError(null);
  };

  return (
    <div className="App">
      <div className="container">
        <header>
          <h1 className="logo-link" onClick={handleReset} style={{ cursor: 'pointer' }}>
            🌪️ EvacGen
          </h1>
          <p className="subtitle">AI-Assisted Evacuation Instruction Generator</p>
          <p className="version">With ML-Powered Risk Prediction & Action Prioritization</p>
        </header>

        <main>
          {!results ? (
            <>
              <div className="mode-toggle">
                <label className="toggle-label">
                  <input
                    type="checkbox"
                    checked={showML}
                    onChange={(e) => setShowML(e.target.checked)}
                  />
                  <span>Enable ML Predictions (Risk Score + Action Prioritization)</span>
                </label>
              </div>

              <UserInputForm onSubmit={handleSubmit} loading={loading} showML={showML} />
            </>
          ) : (
            <div className="results-section">
              <div className="results-header">
                <h2>Your Evacuation Instructions</h2>
                <button className="back-btn" onClick={handleReset}>
                  Generate New Instructions
                </button>
              </div>

              <div className="info-bar">
                <span className="info-item">
                  <strong>Hazard:</strong> {results.hazard?.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase()) || 'N/A'}
                </span>
                <span className="info-item">
                  <strong>Severity:</strong> {results.severity?.charAt(0).toUpperCase() + results.severity?.slice(1) || 'N/A'}
                </span>
                {results.user_context && (
                  <span className="info-item">
                    <strong>Context:</strong> {results.user_context}
                  </span>
                )}
              </div>

              {results.ml_enabled && results.cluster && (
                <ClusterDisplay cluster={results.cluster} />
              )}

              {results.risk_score !== undefined && (
                <RiskScore riskScore={results.risk_score} />
              )}

              {results.ml_actions && (
                <RankedActions actions={results.ml_actions} />
              )}

              {results.instructions && (
                <InstructionsDisplay instructions={results.instructions} />
              )}
            </div>
          )}

          {loading && (
            <div className="loading">
              <div className="spinner"></div>
              <p>Generating your evacuation instructions...</p>
            </div>
          )}

          {error && (
            <div className="error">
              <p>{error}</p>
              <button className="back-btn" onClick={handleReset}>Try Again</button>
            </div>
          )}
        </main>

        <footer>
          <p>Powered by FEMA Ready.gov and American Red Cross guidelines</p>
          <p className="footer-note">EvacGen MVP - AI-Assisted Emergency Preparedness with ML</p>
        </footer>
      </div>
    </div>
  );
}

export default App;

