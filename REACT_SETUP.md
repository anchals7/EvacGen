# ⚛️ React Frontend Setup - Complete Guide

## ✅ Current Status

**All React components are created and ready!** You just need to start Vite properly.

---

## 🚀 Quick Start (React with ML Features)

### Step 1: Start Backend
```bash
python main.py
```
Keep this running in Terminal 1.

### Step 2: Start React Frontend
```bash
npm run dev
```
**Important:** Use `npm run dev` (NOT `npm start`)

This will:
- Start Vite dev server
- Open browser to `http://localhost:3000`
- Show all ML features

### Step 3: Test Features
1. **Enable ML Predictions** (checkbox at top)
2. Select hazard (e.g., "Earthquake")
3. Choose severity (e.g., "High")
4. Select living context (House/Apartment/Mobile Home)
5. Adjust sliders (optional):
   - Preparedness Score
   - Risk Tolerance
   - Mobility Score
6. Click "Generate Instructions"

### Step 4: See Results
You should see:
- ✅ **Cluster Display** - Your user cluster (e.g., "Cluster 3 - High Preparedness")
- ✅ **Risk Score** - Visual risk percentage (e.g., "72% - High Risk")
- ✅ **Ranked Actions** - ML-prioritized action list
- ✅ **Complete Instructions** - LLM-polished evacuation steps

---

## 🔧 Troubleshooting

### Issue: "Cannot find module" errors
**Solution:**
```bash
# Clean install
Remove-Item -Recurse -Force node_modules
Remove-Item -Force package-lock.json
npm install
npm run dev
```

### Issue: "Port 3000 already in use"
**Solution:**
```bash
# Kill process on port 3000, or change port in vite.config.js
```

### Issue: "API connection failed"
**Solution:**
1. Make sure backend is running: `python main.py`
2. Check backend is on port 8000
3. Verify CORS is enabled in `main.py` (it is)

### Issue: ML features not showing
**Solution:**
1. Make sure ML models are trained:
   ```bash
   python setup_ml.py
   ```
2. Check backend logs for "ML models loaded successfully"
3. Enable "ML Predictions" checkbox in UI

---

## 📁 File Structure

```
EvacGen/
├── index.html              # Vite entry point
├── vite.config.js          # Vite configuration
├── package.json            # Dependencies
├── src/
│   ├── index.js           # React entry point
│   ├── index.css          # Global styles
│   ├── App.js             # Main React component
│   ├── App.css            # App styles
│   └── components/
│       ├── UserInputForm.js      # Form with ML sliders
│       ├── ClusterDisplay.js     # User cluster visualization
│       ├── RiskScore.js          # Risk score display
│       ├── RankedActions.js      # ML-prioritized actions
│       └── InstructionsDisplay.js # Final instructions
└── main.py                # Backend (must be running)
```

---

## 🎯 What Each Component Does

| Component | Feature | Status |
|-----------|---------|--------|
| `UserInputForm` | Hazard/severity selection + ML sliders | ✅ Ready |
| `ClusterDisplay` | Shows user cluster (KMeans) | ✅ Ready |
| `RiskScore` | Visual risk percentage | ✅ Ready |
| `RankedActions` | ML-prioritized action list | ✅ Ready |
| `InstructionsDisplay` | Final LLM-polished instructions | ✅ Ready |

---

## 🔄 API Flow

```
User Input (React)
    ↓
POST /api/evacuate_ml
    ↓
Backend (main.py)
    ├─→ Rule Engine (rules.py)
    ├─→ ML Models (ml_models.py)
    │   ├─→ KMeans Clustering
    │   └─→ RandomForest Prioritization
    └─→ LLM Rewriter (llm_rewriter.py)
    ↓
Response with:
- Cluster info
- Risk score
- Ranked actions
- Instructions
    ↓
React Components Display
```

---

## ✅ Verification Checklist

Before testing, verify:

- [ ] Backend running: `python main.py` shows "Uvicorn running"
- [ ] ML models exist: `ls ml_models/*.pkl` shows 2 files
- [ ] Vite installed: `npm list vite` shows version
- [ ] React components exist: `ls src/components/` shows 5 files
- [ ] API accessible: `curl http://localhost:8000/api/health` works

---

## 🎉 Expected Behavior

When everything works:

1. **Backend starts** → Shows "ML models loaded successfully"
2. **Vite starts** → Shows "Local: http://localhost:3000"
3. **Browser opens** → Shows React UI with ML toggle
4. **Generate instructions** → Shows all ML features:
   - Cluster badge with description
   - Risk score circle with percentage
   - Ranked action list (1-5 priority)
   - Complete instructions

---

## 🆘 Still Not Working?

If `npm run dev` still fails:

1. **Check Node version:** `node --version` (should be 16+)
2. **Reinstall everything:**
   ```bash
   Remove-Item -Recurse -Force node_modules
   Remove-Item -Force package-lock.json
   npm install
   npm run dev
   ```
3. **Check for errors:** Look at terminal output for specific errors
4. **Alternative:** Use simple HTML frontend (`python main.py` → `http://localhost:8000`)

---

## 📝 Notes

- **Vite is faster** than create-react-app
- **No webpack issues** - Vite uses esbuild
- **Hot reload works** - Changes appear instantly
- **All ML features** are accessible via React UI
- **Simple HTML** still works for basic testing

