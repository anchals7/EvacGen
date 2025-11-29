# 🚀 EvacGen MVP - Complete Setup Guide

This guide will walk you through setting up both the **original rule-based system** and the **new ML-enhanced system**.

---

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.8+** installed ([Download Python](https://www.python.org/downloads/))
- **Node.js 16+** and npm installed ([Download Node.js](https://nodejs.org/))
- **Google Gemini API Key** ([Get free API key](https://makersuite.google.com/app/apikey))
- **Git** (optional, for cloning)

Verify installations:
```bash
python --version    # Should show Python 3.8 or higher
node --version      # Should show v16 or higher
npm --version       # Should show version number
```

---

## 🔧 Step 1: Project Setup

### 1.1 Navigate to Project Directory

```bash
cd C:\Users\ancha\Desktop\EvacGen
```

### 1.2 Create Virtual Environment (Recommended)

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt when activated.

---

## 🐍 Step 2: Python Dependencies

### 2.1 Install Python Packages

With your virtual environment activated:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This installs:
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `google-generativeai` - Gemini API
- `pandas` - Data manipulation
- `numpy` - Numerical computing
- `scikit-learn` - ML models
- `pydantic` - Data validation

### 2.2 Verify Installation

```bash
python -c "import fastapi, pandas, sklearn; print('✅ All packages installed!')"
```

---

## 🔑 Step 3: Environment Variables Setup

### 3.1 Create `.env` File

Create a file named `.env` in the project root (`C:\Users\ancha\Desktop\EvacGen\.env`):

**Windows (PowerShell):**
```powershell
New-Item -Path .env -ItemType File
```

**Windows (Command Prompt):**
```cmd
type nul > .env
```

**Linux/Mac:**
```bash
touch .env
```

### 3.2 Add Your API Key to `.env`

Open `.env` in a text editor and add:

```env
GEMINI_API_KEY=your-actual-api-key-here
```

**Example:**
```env
GEMINI_API_KEY=AIzaSyAbCdEfGhIjKlMnOpQrStUvWxYz1234567
```

### 3.3 Alternative: Set Environment Variable Directly

If you prefer not to use `.env` file:

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="your-actual-api-key-here"
```

**Windows (Command Prompt):**
```cmd
set GEMINI_API_KEY=your-actual-api-key-here
```

**Linux/Mac:**
```bash
export GEMINI_API_KEY="your-actual-api-key-here"
```

**Note:** If using environment variables directly, you'll need to set them each time you open a new terminal.

---

## 🤖 Step 4: ML Models Setup (Optional but Recommended)

### 4.1 Generate Training Data

```bash
python ml_data_generator.py
```

This creates:
- `ml_data/users.csv` - 150 synthetic users
- `ml_data/hazard_actions.csv` - Training data for action prioritization

**Expected output:**
```
🔄 Generating synthetic ML training data...
✅ Saved user data to ml_data/users.csv (150 users)
✅ Saved hazard-action data to ml_data/hazard_actions.csv (2250 samples)
```

### 4.2 Train ML Models

```bash
python ml_models.py
```

Or use the setup script:
```bash
python setup_ml.py
```

This creates:
- `ml_models/user_cluster_model.pkl` - KMeans clustering model
- `ml_models/action_priority_model.pkl` - RandomForest prioritization model

**Expected output:**
```
🔄 Training ML models...
📊 Training user clustering model (KMeans)...
🎯 Training action prioritization model (RandomForest)...
✅ Saved cluster model to ml_models/user_cluster_model.pkl
✅ Saved priority model to ml_models/action_priority_model.pkl
```

### 4.3 Verify ML Models

```bash
python -c "from ml_models import load_models; load_models(); print('✅ ML models loaded successfully!')"
```

---

## ⚛️ Step 5: React Frontend Setup

### 5.1 Install Node Dependencies

Open a **new terminal** (keep venv activated in the first one) and navigate to project:

```bash
cd C:\Users\ancha\Desktop\EvacGen
npm install
```

This installs React and dependencies (may take a few minutes).

### 5.2 Verify React Installation

```bash
npm list react react-dom
```

---

## 🚀 Step 6: Starting the Application

### 6.1 Start FastAPI Backend

**Terminal 1** (with venv activated):

```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Expected output:**
```
INFO:     Started server process
INFO:     Waiting for application startup.
✅ ML models loaded successfully  (if models are available)
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Test backend:**
- Open browser: `http://localhost:8000/api/health`
- Should see: `{"status":"healthy","api_key_configured":true,"ml_models_loaded":true}`

### 6.2 Start React Frontend

**Terminal 2** (new terminal, no venv needed):

```bash
cd C:\Users\ancha\Desktop\EvacGen
npm start
```

**Expected output:**
```
Compiled successfully!

You can now view evacgen-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

The browser should automatically open to `http://localhost:3000`

---

## 🧪 Step 7: Testing

### 7.1 Test Original Rule-Based System

#### Option A: Simple HTML Frontend

1. **Stop React** (Ctrl+C in Terminal 2)
2. **Keep backend running** (Terminal 1)
3. Open browser: `http://localhost:8000`
4. You'll see the simple HTML interface
5. Select a hazard (e.g., "Earthquake")
6. Choose severity (e.g., "High")
7. Click "Generate Instructions"
8. Review the rule-based instructions

#### Option B: API Testing (Command Line)

**Test with curl (if available):**
```bash
curl "http://localhost:8000/api/evacuate?hazard=earthquake&severity=high&use_llm=true"
```

**Or use Python:**
```bash
python -c "import requests; r = requests.get('http://localhost:8000/api/evacuate?hazard=earthquake&severity=high'); print(r.json())"
```

**Or use CLI tool:**
```bash
python cli.py earthquake --severity high
```

### 7.2 Test ML-Enhanced System

#### Option A: React Frontend (Recommended)

1. **Ensure both backend and React are running**
2. Open `http://localhost:3000`
3. **Enable ML Predictions** (checkbox at top)
4. Fill in the form:
   - Select hazard: "Earthquake"
   - Severity: "High"
   - Living Context: "House"
   - Adjust sliders (optional):
     - Preparedness Score: 0.7
     - Risk Tolerance: 0.3
     - Mobility Score: 0.8
5. Click "Generate Instructions"
6. You should see:
   - **Cluster Display** (e.g., "Cluster 3 - High Preparedness")
   - **Risk Score** (e.g., "72% - High Risk")
   - **Ranked Actions** (ML-prioritized list)
   - **Complete Instructions** (LLM-polished)

#### Option B: API Testing

**Test cluster prediction:**
```bash
curl -X POST "http://localhost:8000/api/predict_cluster" ^
  -H "Content-Type: application/json" ^
  -d "{\"preparedness_score\":0.7,\"risk_tolerance\":0.3,\"mobility_score\":0.8}"
```

**Test action prioritization:**
```bash
curl -X POST "http://localhost:8000/api/predict_actions" ^
  -H "Content-Type: application/json" ^
  -d "{\"hazard\":\"earthquake\",\"severity\":\"high\",\"user_context\":\"house\"}"
```

**Test combined ML endpoint:**
```bash
curl -X POST "http://localhost:8000/api/evacuate_ml?use_llm=true&combine_with_rules=true" ^
  -H "Content-Type: application/json" ^
  -d "{\"hazard\":\"earthquake\",\"severity\":\"high\",\"user_context\":\"house\",\"user_features\":{\"preparedness_score\":0.7,\"risk_tolerance\":0.3,\"mobility_score\":0.8}}"
```

**Note:** On Linux/Mac, use `\` instead of `^` for line continuation.

### 7.3 Test Both Systems Side-by-Side

1. **Open two browser tabs:**
   - Tab 1: `http://localhost:8000` (Simple HTML - Rule-based)
   - Tab 2: `http://localhost:3000` (React - ML-enhanced)

2. **Generate instructions for the same hazard in both**
3. **Compare outputs:**
   - Tab 1: Simple rule-based instructions
   - Tab 2: ML-enhanced with risk score, cluster, and prioritized actions

---

## 📊 Step 8: Verify Everything Works

### 8.1 Health Check

```bash
curl http://localhost:8000/api/health
```

Should return:
```json
{
  "status": "healthy",
  "api_key_configured": true,
  "ml_models_loaded": true
}
```

### 8.2 List Available Hazards

```bash
curl http://localhost:8000/api/hazards
```

### 8.3 Test Different Hazards

Try these combinations:

| Hazard | Severity | Expected Behavior |
|--------|----------|-------------------|
| earthquake | high | High risk, immediate actions prioritized |
| wildfire | medium | Medium risk, evacuation focus |
| flood | low | Lower risk, preparation focus |
| tornado | high | Very high risk, shelter-in-place priority |

---

## 🔍 Troubleshooting

### Issue: "Module not found" errors

**Solution:**
```bash
# Ensure venv is activated
# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "ML models not available"

**Solution:**
```bash
# Run ML setup
python setup_ml.py

# Verify models exist
dir ml_models\*.pkl  # Windows
ls ml_models/*.pkl   # Linux/Mac
```

### Issue: "GEMINI_API_KEY not found"

**Solution:**
1. Check `.env` file exists in project root
2. Verify API key is correct (no extra spaces)
3. Or set environment variable directly:
   ```powershell
   $env:GEMINI_API_KEY="your-key"
   ```

### Issue: React won't start

**Solution:**
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json  # Linux/Mac
rmdir /s node_modules & del package-lock.json  # Windows

npm install
npm start
```

### Issue: Port 8000 or 3000 already in use

**Solution:**
- **Backend:** Change port in `main.py` or use:
  ```bash
  uvicorn main:app --port 8001
  ```
- **React:** Set `PORT=3001` before `npm start` or edit `package.json`

### Issue: CORS errors in browser

**Solution:**
- Ensure backend is running on port 8000
- Check React proxy in `package.json` points to `http://localhost:8000`
- Or update `API_BASE_URL` in `src/App.js`

---

## 📝 Quick Reference

### File Structure After Setup

```
EvacGen/
├── .env                          # Your API key (gitignored)
├── venv/                         # Virtual environment
├── node_modules/                 # React dependencies
├── ml_data/                      # Generated training data
│   ├── users.csv
│   └── hazard_actions.csv
├── ml_models/                    # Trained ML models
│   ├── user_cluster_model.pkl
│   └── action_priority_model.pkl
└── [all your source files]
```

### Common Commands

```bash
# Activate venv
.\venv\Scripts\Activate.ps1        # Windows PowerShell
venv\Scripts\activate.bat          # Windows CMD
source venv/bin/activate           # Linux/Mac

# Start backend
python main.py

# Start React frontend
npm start

# Generate ML data
python ml_data_generator.py

# Train ML models
python ml_models.py

# Quick setup (all ML steps)
python setup_ml.py

# Test CLI
python cli.py earthquake --severity high
```

---

## ✅ Checklist

Before you consider setup complete:

- [ ] Python virtual environment created and activated
- [ ] All Python packages installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with `GEMINI_API_KEY`
- [ ] ML data generated (`ml_data/` directory exists)
- [ ] ML models trained (`ml_models/` directory with `.pkl` files)
- [ ] Node dependencies installed (`npm install`)
- [ ] Backend starts without errors (`python main.py`)
- [ ] React frontend starts without errors (`npm start`)
- [ ] Health check returns `ml_models_loaded: true`
- [ ] Can generate instructions in simple HTML frontend
- [ ] Can generate ML-enhanced instructions in React frontend
- [ ] Cluster display shows correctly
- [ ] Risk score displays correctly
- [ ] Ranked actions appear in order

---

## 🎉 You're All Set!

You now have:
- ✅ **Original Rule-Based System** - Works at `http://localhost:8000`
- ✅ **ML-Enhanced System** - Works at `http://localhost:3000`
- ✅ **API Endpoints** - Available for integration
- ✅ **CLI Tool** - For command-line usage

**Next Steps:**
- Try different hazard/severity combinations
- Adjust user features sliders to see cluster changes
- Compare rule-based vs ML-enhanced outputs
- Explore the API endpoints for integration

Happy evacuating! 🌪️

