# 🌪️ EvacGen MVP - AI-Assisted Evacuation Instruction Generator

A simple, actionable evacuation guidance system that combines universal preparedness rules with hazard-specific instructions, enhanced by AI for clarity and coherence.

## 🎯 Features

- **Universal + Hazard-Specific Rules**: Based on FEMA Ready.gov and American Red Cross guidelines
- **AI-Enhanced Instructions**: Uses Google Gemini to rewrite and polish evacuation steps
- **ML-Powered Predictions**: Risk score prediction and action prioritization using RandomForest
- **User Clustering**: KMeans-based user clustering for personalized recommendations
- **15+ Hazard Types**: Supports earthquakes, wildfires, floods, hurricanes, tornadoes, and more
- **Severity Levels**: Low, Medium, and High severity options
- **Modern React Frontend**: Beautiful, responsive interface with custom color palette
- **RESTful API**: FastAPI backend for easy integration

## 🚀 Quick Start

> **📖 For detailed setup instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)**  
> **⚡ For a quick 5-minute setup, see [QUICK_START.md](QUICK_START.md)**  
> **🧪 To verify your setup, run: `python test_setup.py`**

### Prerequisites

- Python 3.8 or higher
- Node.js 16+ and npm (for React frontend)
- Google Gemini API key (free tier available at [Google AI Studio](https://makersuite.google.com/app/apikey))

### Quick Installation

1. **Clone or download this repository**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up ML models** (required for ML features):
   ```bash
   # Generate synthetic training data
   python ml_data_generator.py
   
   # Train ML models
   python ml_models.py
   ```
   
   This will create:
   - `ml_data/` directory with training data
   - `ml_models/` directory with trained models (KMeans + RandomForest)
   
   **Note**: ML features are optional. The system works without them using rule-based approach only.

4. **Set up your Gemini API key**:
   
   **Windows (PowerShell)**:
   ```powershell
   $env:GEMINI_API_KEY="your-api-key-here"
   ```
   
   **Windows (Command Prompt)**:
   ```cmd
   set GEMINI_API_KEY=your-api-key-here
   ```
   
   **Linux/Mac**:
   ```bash
   export GEMINI_API_KEY="your-api-key-here"
   ```
   
   Or create a `.env` file (optional):
   ```
   GEMINI_API_KEY=your-api-key-here
   ```

5. **Install React frontend dependencies** (optional - for React UI):
   ```bash
   npm install
   ```

6. **Run the application**:
   
   **Option A: React Frontend (Recommended)**
   ```bash
   # Terminal 1: Start FastAPI backend
   python main.py
   
   # Terminal 2: Start React frontend (Vite)
   npm run dev
   ```
   Then open `http://localhost:3000`
   
   **Option B: Simple HTML Frontend**
   ```bash
   python main.py
   ```
   Then open `http://localhost:8000`

## 📖 Usage

### Web Interface

1. Select a hazard type from the dropdown
2. Choose a severity level (Low, Medium, High)
3. Optionally toggle AI enhancement (enabled by default)
4. Click "Generate Instructions"
5. Review your personalized evacuation instructions

### Command Line Interface

Generate instructions from the terminal:

```bash
# Basic usage
python cli.py earthquake --severity high

# Without AI rewriting
python cli.py wildfire --severity medium --no-llm

# List all available hazards
python cli.py --list-hazards
```

### API Endpoints

#### Generate Instructions (Rule-Based)
```
GET /api/evacuate?hazard=earthquake&severity=high&use_llm=true
```

**Parameters**:
- `hazard` (required): Type of hazard (e.g., "earthquake", "wildfire")
- `severity` (optional): Severity level - "low", "medium", or "high" (default: "medium")
- `use_llm` (optional): Whether to use AI rewriting - true/false (default: true)

**Response**:
```json
{
  "hazard": "earthquake",
  "severity": "high",
  "instructions": "1. Monitor official alerts...",
  "raw_steps_count": 9
}
```

#### Generate Instructions with ML (Recommended)
```
POST /api/evacuate_ml
Content-Type: application/json

{
  "hazard": "earthquake",
  "severity": "high",
  "user_context": "house",
  "user_features": {
    "preparedness_score": 0.7,
    "risk_tolerance": 0.3,
    "mobility_score": 0.8
  }
}
```

**Response**:
```json
{
  "hazard": "earthquake",
  "severity": "high",
  "risk_score": 0.72,
  "cluster": {
    "cluster_id": 2,
    "cluster_label": "Cluster 3",
    "description": "High Preparedness - Low Risk Tolerance"
  },
  "ml_actions": [
    {
      "action_id": "a1",
      "action_name": "Monitor alerts and stay informed",
      "priority_score": 0.25,
      "rank": 1
    },
    ...
  ],
  "instructions": "1. Monitor official alerts..."
}
```

#### Predict User Cluster
```
POST /api/predict_cluster
Content-Type: application/json

{
  "preparedness_score": 0.7,
  "risk_tolerance": 0.3,
  "mobility_score": 0.8
}
```

#### Predict Action Priorities
```
POST /api/predict_actions
Content-Type: application/json

{
  "hazard": "earthquake",
  "severity": "high",
  "user_context": "house"
}
```

#### Get Available Hazards
```
GET /api/hazards
```

**Response**:
```json
{
  "hazards": ["earthquake", "wildfire", "flood", ...],
  "count": 15
}
```

#### Health Check
```
GET /api/health
```

## 🏗️ Architecture

### Rule-Based Flow (Original)
```
User Input (hazard + severity)
        ↓
   Rule Engine
(Universal + Hazard-Specific Rules)
        ↓
   LLM Rewriter (Gemini)
        ↓
Final Evacuation Instructions
```

### ML-Enhanced Flow (New)
```
User Input (hazard + severity + user context + features)
        ↓
   ┌─────────────────┬──────────────────┐
   │                  │                   │
Rule Engine      ML Models
   │                  │                   │
   │            KMeans Clustering         │
   │            RandomForest Priority      │
   │                  │                   │
   └──────────────────┼───────────────────┘
                      ↓
            Combined Predictions
        (Risk Score + Ranked Actions)
                      ↓
            LLM Rewriter (Gemini)
                      ↓
        Final Instructions with ML Insights
```

## 📁 Project Structure

```
EvacGen/
├── main.py                  # FastAPI backend
├── rules.py                 # Rule engine (universal + hazard-specific)
├── llm_rewriter.py          # Gemini API integration
├── ml_data_generator.py     # Generate synthetic training data
├── ml_models.py             # ML models (KMeans + RandomForest)
├── cli.py                   # Command-line interface
│
├── ml_data/                 # Generated training data (gitignored)
│   ├── users.csv
│   └── hazard_actions.csv
│
├── ml_models/               # Trained models (gitignored)
│   ├── user_cluster_model.pkl
│   └── action_priority_model.pkl
│
├── src/                     # React frontend
│   ├── App.js
│   ├── App.css
│   ├── index.js
│   ├── index.css
│   └── components/
│       ├── UserInputForm.js
│       ├── ClusterDisplay.js
│       ├── RiskScore.js
│       ├── RankedActions.js
│       └── InstructionsDisplay.js
│
├── public/                  # React public files
│   └── index.html
│
├── index.html              # Simple HTML frontend (fallback)
├── styles.css              # Simple frontend styling
├── script.js               # Simple frontend JavaScript
│
├── package.json            # React dependencies
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🎨 Color Palette

- **#3D3522** - Dark Khaki (Primary dark)
- **#4A444D** - Dark Khaki variant (Secondary dark)
- **#386150** - Hunter Green (Accent)
- **#58B09C** - Ocean Mist (Primary accent)
- **#CAF7E2** - Frosted Mint (Light background)

## 🔧 Supported Hazards

- Earthquake
- Wildfire
- Flood
- Hurricane
- Tornado
- Winter Storm
- Extreme Heat
- Landslide
- Tsunami
- Pandemic
- Power Outage
- Chemical Spill
- Volcano
- Drought
- Thunderstorm

## 🛠️ Tech Stack

- **Backend**: Python 3.8+, FastAPI
- **AI/LLM**: Google Gemini (free tier)
- **ML/AI**: scikit-learn (KMeans, RandomForest), pandas, numpy
- **Frontend**: React 18, HTML5, CSS3
- **Server**: Uvicorn (ASGI server)

## 📝 Notes

- **ML Models**: The system uses synthetic data for training. In production, you'd train on real user data.
- **Fallback Support**: The system gracefully falls back to rule-based approach if ML models aren't available
- **Gemini API**: Uses fallback formatter if the Gemini API is unavailable or fails
- **Rules Source**: All rules are based on FEMA Ready.gov and American Red Cross guidelines
- **User Clustering**: 3 clusters (Low Preparedness, Moderate, High Preparedness)
- **Action Prioritization**: 5 core actions ranked by ML model based on hazard, severity, and context

## 🐛 Troubleshooting

### API Key Issues
- Ensure `GEMINI_API_KEY` environment variable is set
- Verify your API key is valid at [Google AI Studio](https://makersuite.google.com/app/apikey)

### Port Already in Use
- Change the port in `main.py` or use: `uvicorn main:app --port 8001`
- For React, change port in `package.json` or use: `PORT=3001 npm start`

### ML Models Not Loading
- Ensure you've run `python ml_data_generator.py` and `python ml_models.py`
- Check that `ml_models/` directory contains `.pkl` files
- The system will work without ML models using rule-based approach only

### CORS Issues
- The API allows all origins by default for development. In production, update CORS settings in `main.py`

## 📄 License

This project is provided as-is for educational and demonstration purposes.

## 🙏 Credits

- Rules sourced from [FEMA Ready.gov](https://www.ready.gov)
- Rules sourced from [American Red Cross](https://www.redcross.org)
- Powered by Google Gemini AI

---

**EvacGen MVP** - Helping people prepare for emergencies, one instruction at a time. 🌪️

