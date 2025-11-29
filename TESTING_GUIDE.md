# 🧪 EvacGen Testing Guide

## Quick Overview

You have **3 ways** to test the project:

1. **Simple HTML Frontend** (Easiest - No npm needed)
2. **React Frontend** (Advanced - Requires Vite)
3. **CLI Tool** (Command line)

---

## ✅ What's Working

### Backend Components ✅
- ✅ FastAPI server (`main.py`)
- ✅ Rule engine (`rules.py`) - 15+ hazards
- ✅ LLM rewriter (`llm_rewriter.py`) - Gemini API with auto-fallback
- ✅ ML models (`ml_models.py`) - KMeans + RandomForest
- ✅ All API endpoints

### Frontend Components ✅
- ✅ Simple HTML frontend (`simple_index.html`, `styles.css`, `script.js`)
- ✅ React components (`src/` folder) - All created, needs Vite to run

---

## 🚀 Testing Methods

### Method 1: Simple HTML Frontend (RECOMMENDED - Easiest)

**No npm required!** This is the simplest way to test everything.

#### Steps:
1. **Start the backend:**
   ```bash
   python main.py
   ```

2. **Open your browser:**
   Go to: `http://localhost:8000`

3. **Test the interface:**
   - Select a hazard (e.g., "Earthquake")
   - Choose severity (Low/Medium/High)
   - Click "Generate Instructions"
   - See the results!

#### What you can test:
- ✅ Rule-based instructions
- ✅ LLM-enhanced instructions (if Gemini API key is set)
- ✅ All 15+ hazard types
- ✅ Severity levels
- ✅ API endpoints work

**This is the fastest way to demo your project!**

---

### Method 2: React Frontend (Advanced - ML Features)

**Requires npm/Vite** - Shows ML features (clusters, risk scores, ranked actions)

#### Steps:
1. **Start the backend:**
   ```bash
   python main.py
   ```

2. **Start React frontend (in a NEW terminal):**
   ```bash
   npm run dev
   ```
   **Note:** Use `npm run dev` (NOT `npm start`)

3. **Open your browser:**
   Go to: `http://localhost:3000`

4. **Test the interface:**
   - Enable "ML Predictions" checkbox
   - Select hazard, severity, context
   - Adjust sliders (preparedness, risk tolerance, mobility)
   - Click "Generate Instructions"
   - See ML-enhanced results with:
     - User cluster display
     - Risk score visualization
     - Ranked action priorities
     - Complete instructions

#### What you can test:
- ✅ All features from Method 1
- ✅ ML risk prediction
- ✅ User clustering (KMeans)
- ✅ Action prioritization (RandomForest)
- ✅ Visual cluster display
- ✅ Risk score visualization

---

### Method 3: CLI Tool (Command Line)

**Quick testing without a browser**

#### Steps:
```bash
# Basic usage
python cli.py earthquake --severity high

# Without LLM
python cli.py wildfire --severity medium --no-llm

# List all hazards
python cli.py --list-hazards
```

#### What you can test:
- ✅ Rule engine output
- ✅ LLM rewriting
- ✅ All hazards
- ✅ Quick command-line testing

---

## 📋 Component Checklist

### Backend ✅
- [x] `main.py` - FastAPI server
- [x] `rules.py` - Rule engine (universal + hazard-specific)
- [x] `llm_rewriter.py` - Gemini API integration with auto-fallback
- [x] `ml_models.py` - ML models (KMeans + RandomForest)
- [x] `ml_data_generator.py` - Data generation
- [x] `cli.py` - Command-line interface

### Frontend ✅
- [x] `simple_index.html` - Simple HTML UI
- [x] `styles.css` - Styling
- [x] `script.js` - Frontend JavaScript
- [x] `src/App.js` - React main component
- [x] `src/components/` - All React components:
  - [x] `UserInputForm.js`
  - [x] `ClusterDisplay.js`
  - [x] `RiskScore.js`
  - [x] `RankedActions.js`
  - [x] `InstructionsDisplay.js`

### API Endpoints ✅
- [x] `GET /` - Serves simple HTML frontend
- [x] `GET /api/hazards` - List available hazards
- [x] `GET /api/evacuate` - Rule-based instructions
- [x] `POST /api/predict_cluster` - User clustering
- [x] `POST /api/predict_actions` - Action prioritization
- [x] `POST /api/evacuate_ml` - Combined ML + rules
- [x] `GET /api/health` - Health check

---

## 🎯 Recommended Testing Flow

### For Quick Demo (5 minutes):
1. Start backend: `python main.py`
2. Open browser: `http://localhost:8000`
3. Test a few hazards
4. Done! ✅

### For Full Feature Demo (10 minutes):
1. Start backend: `python main.py`
2. Start React: `npm run dev` (new terminal)
3. Open browser: `http://localhost:3000`
4. Enable ML predictions
5. Test with different user profiles
6. See all ML features! ✅

### For API Testing:
1. Start backend: `python main.py`
2. Test endpoints:
   ```bash
   curl http://localhost:8000/api/health
   curl "http://localhost:8000/api/evacuate?hazard=earthquake&severity=high"
   ```

---

## 🔧 Prerequisites Check

Before testing, make sure:

- [x] Python dependencies installed: `pip install -r requirements.txt`
- [x] ML models trained (optional): `python setup_ml.py`
- [x] Gemini API key set: `.env` file with `GEMINI_API_KEY=your-key`
- [x] For React: Node modules installed: `npm install`

---

## 🐛 Troubleshooting

### Backend won't start?
- Check if port 8000 is available
- Verify Python dependencies: `pip install -r requirements.txt`
- Check API key: `python test_setup.py`

### Simple HTML frontend not loading?
- Make sure backend is running
- Check browser console for errors
- Verify `simple_index.html`, `styles.css`, `script.js` exist

### React frontend won't start?
- Use `npm run dev` (NOT `npm start`)
- If errors, try: `rm -rf node_modules && npm install`
- Check that Vite is installed: `npm list vite`

### ML features not showing?
- Verify ML models exist: `ls ml_models/*.pkl`
- If missing, run: `python setup_ml.py`
- Check backend logs for ML model loading

---

## 📊 What Each Component Does

| Component | Purpose | Status |
|-----------|---------|--------|
| `main.py` | FastAPI server, serves frontend + API | ✅ Working |
| `rules.py` | Generates base evacuation steps | ✅ Working |
| `llm_rewriter.py` | Polishes steps with Gemini AI | ✅ Working |
| `ml_models.py` | ML predictions (risk, clustering) | ✅ Working |
| `simple_index.html` | Simple web UI | ✅ Working |
| React components | Advanced UI with ML visuals | ✅ Created, needs Vite |
| `cli.py` | Command-line interface | ✅ Working |

---

## 🎉 Summary

**Easiest way to test:** 
```bash
python main.py
# Then open http://localhost:8000
```

**Everything is working!** The simple HTML frontend gives you full access to all features except the advanced ML visualizations (which need React/Vite).

