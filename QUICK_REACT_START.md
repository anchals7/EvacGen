# ⚡ Quick React Frontend Start

## 🚀 2-Step Process

### Terminal 1: Backend
```bash
python main.py
```
**Wait for:** "Uvicorn running on http://0.0.0.0:8000"

### Terminal 2: React Frontend
```bash
npm run dev
```
**Wait for:** "Local: http://localhost:3000"

### Browser
Open: `http://localhost:3000`

---

## ✅ What You'll See

1. **Form with ML toggle** at the top
2. **Hazard dropdown** - Select from 15+ hazards
3. **Severity buttons** - Low/Medium/High
4. **Living context** dropdown (if ML enabled)
5. **Personal sliders** (if ML enabled):
   - Preparedness Score
   - Risk Tolerance  
   - Mobility Score
6. **Generate button**

---

## 🎯 After Clicking Generate

You'll see (if ML enabled):
- **Cluster badge** - Your user cluster
- **Risk score circle** - Percentage with color
- **Ranked actions** - Top 5 prioritized actions
- **Complete instructions** - LLM-polished steps

---

## 🐛 If It Doesn't Work

1. **Check backend is running:** `curl http://localhost:8000/api/health`
2. **Check Vite started:** Look for "Local: http://localhost:3000"
3. **Check browser console:** F12 → Console tab for errors
4. **Verify ML models:** `ls ml_models/*.pkl` should show 2 files

---

## 📝 Commands Reference

```bash
# Start backend
python main.py

# Start React (in new terminal)
npm run dev

# Check if working
curl http://localhost:8000/api/health
```

That's it! 🎉

