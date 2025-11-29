# ⚡ Quick Start Guide

**For detailed instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)**

## 🎯 5-Minute Setup

### 1. Create Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
npm install
```

### 3. Set API Key
Create `.env` file:
```env
GEMINI_API_KEY=your-api-key-here
```

### 4. Setup ML Models (Optional)
```bash
python setup_ml.py
```

### 5. Start Application

**Terminal 1 (Backend):**
```bash
python main.py
```

**Terminal 2 (Frontend):**
```bash
npm start
```

### 6. Open Browser
- React UI: `http://localhost:3000`
- Simple HTML: `http://localhost:8000`

---

## 🧪 Quick Test

### Test Rule-Based System
```bash
python cli.py earthquake --severity high
```

### Test ML System
1. Open `http://localhost:3000`
2. Enable "ML Predictions"
3. Select hazard and severity
4. Click "Generate Instructions"

---

## 📚 Full Documentation

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for:
- Detailed step-by-step instructions
- Troubleshooting guide
- API testing examples
- File structure explanation

