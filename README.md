# 🌪️ EvacGen - AI-Assisted Evacuation Instruction Generator

> **Empowering communities with intelligent, personalized emergency preparedness through the fusion of authoritative safety guidelines, machine learning, and natural language processing.**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18-blue.svg)](https://reactjs.org/)
[![ML](https://img.shields.io/badge/ML-scikit--learn-orange.svg)](https://scikit-learn.org/)

---

## 🎯 Project Overview

**EvacGen** is an intelligent evacuation instruction system that combines **FEMA and Red Cross safety guidelines** with **machine learning** and **AI-powered natural language processing** to deliver personalized, actionable evacuation guidance. Whether facing an earthquake, wildfire, flood, or any of 15+ hazard types, EvacGen generates clear, prioritized instructions tailored to your specific situation and risk profile.

### Why This Matters

Natural disasters and emergencies don't wait. When seconds count, people need clear, actionable guidance they can trust. EvacGen bridges the gap between comprehensive safety knowledge and individual user needs by:

- **Personalizing** evacuation instructions based on user context (living situation, preparedness level, mobility)
- **Prioritizing** actions using ML risk assessment
- **Clarifying** complex safety guidelines through AI-powered natural language processing
- **Scaling** from individual use to community-wide emergency preparedness

---

## 🎬 Demo

**📹 Video Demo:** https://youtu.be/8iMvJAK2qrY

*Watch EvacGen in action: See how ML-powered risk prediction and personalized clustering transform standard evacuation guidelines into actionable, user-specific instructions.*

---

## ✨ Key Features

### 🧠 Intelligent Instruction Generation
- **Rule-Based Foundation**: 5 universal preparedness rules + 15+ hazard-specific guidelines sourced from FEMA Ready.gov and American Red Cross
- **AI Enhancement**: Google Gemini LLM rewrites and polishes instructions for clarity and coherence
- **Automatic Fallback**: Gracefully handles API failures with formatted rule-based output

### 🤖 Machine Learning Integration
- **Risk Prediction**: RandomForest model predicts evacuation risk scores (0-1) based on hazard type, severity, and user context
- **User Clustering**: KMeans clustering identifies user preparedness profiles (Low/Moderate/High) for personalized recommendations
- **Action Prioritization**: ML model ranks evacuation actions by priority, ensuring critical steps are emphasized first

### 🎨 Modern, Responsive Interface
- **React Frontend**: Beautiful, interactive UI with real-time ML visualizations
- **Simple HTML Alternative**: Lightweight fallback interface (no npm required)
- **Custom Design**: Thoughtfully crafted color palette and UX optimized for emergency situations

### 🔌 Flexible Architecture
- **RESTful API**: FastAPI backend for easy integration
- **CLI Tool**: Command-line interface for quick testing and automation
- **Dual Frontend Support**: React (advanced features) or simple HTML (quick deployment)

---

## 🛠️ Technology Stack

### Backend & AI
- **FastAPI** - Modern, high-performance web framework
- **Google Gemini AI** - Free-tier LLM for instruction enhancement
- **scikit-learn** - KMeans clustering & RandomForest regression
- **pandas & numpy** - Data processing and ML pipeline

### Frontend
- **React 18** - Component-based UI with hooks
- **Vite** - Lightning-fast build tool and dev server
- **Modern CSS** - Responsive design with custom color palette

### ML Pipeline
- **KMeans Clustering** - 3-cluster user segmentation (preparedness profiles)
- **RandomForest Regressor** - Multi-output action priority prediction
- **Synthetic Data Generation** - Beta distribution-based training data

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+ (for React frontend)
- Google Gemini API key ([free tier available](https://makersuite.google.com/app/apikey))

### Installation

```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Set up ML models (optional but recommended)
python setup_ml.py

# 3. Configure API key
# Create .env file with: GEMINI_API_KEY=your-key

# 4. Install React dependencies (for advanced UI)
npm install
```

### Running the Application

**Simple HTML Frontend (Easiest):**
```bash
python main.py
# Open http://localhost:8000
```

**React Frontend (ML Features):**
```bash
# Terminal 1
python main.py

# Terminal 2
npm run dev
# Open http://localhost:3000
```

> 📖 **For detailed setup instructions, see [DEVELOPER.md](DEVELOPER.md)**

---

## 🎯 How It Works

### 1. Rule Engine
Generates structured evacuation steps using:
- **5 Universal Rules**: Applied to all hazards (monitoring, preparation, emergency kits, safety plans, protective actions)
- **Hazard-Specific Rules**: Tailored guidelines for each of 15+ hazard types
- **Severity Modifiers**: Contextual adjustments based on threat level

### 2. Machine Learning Layer
- **User Clustering**: Analyzes preparedness score, risk tolerance, and mobility to assign user to one of 3 clusters
- **Risk Prediction**: Calculates evacuation risk score (0-1) using hazard, severity, and context features
- **Action Prioritization**: Ranks 5 core evacuation actions by predicted importance

### 3. AI Enhancement
- **LLM Rewriting**: Google Gemini processes structured steps into clear, cohesive instructions
- **Automatic Fallback**: Tries multiple Gemini models until one works (free-tier compatible)
- **Natural Language**: Transforms technical guidelines into user-friendly, actionable steps

### 4. User Interface
- **Interactive Forms**: Hazard selection, severity levels, personal profile inputs
- **Visual Feedback**: Cluster badges, risk score circles, prioritized action lists
- **Responsive Design**: Works on desktop, tablet, and mobile devices

---

## 📊 ML Model Details

### Current Implementation (MVP)
- **Training Data**: Synthetic data generated using beta distributions and domain knowledge
- **User Clustering**: KMeans with 3 clusters (n_clusters=3)
- **Action Prioritization**: RandomForest with 100 estimators
- **Features**: Hazard type, severity level, user context (apartment/house/mobile_home), user profile scores

### Future Enhancements
- **Real User Data**: Train on anonymized emergency response data
- **Deep Learning**: Explore neural networks for more complex pattern recognition
- **Temporal Features**: Incorporate time-based factors (season, weather patterns)
- **Geographic Context**: Location-specific risk factors and evacuation routes
- **Ensemble Methods**: Combine multiple ML models for improved accuracy

---

## 🎓 Project Goals & Vision

### Current MVP Status
This is a **Minimum Viable Product** demonstrating:
- ✅ Integration of authoritative safety guidelines (FEMA/Red Cross)
- ✅ ML-powered personalization and risk assessment
- ✅ AI-enhanced instruction clarity
- ✅ Modern, scalable architecture
- ✅ Production-ready API design

### Long-Term Vision
- **Real-World Data Integration**: Train models on actual emergency response outcomes
- **Community Features**: Share preparedness plans, neighborhood coordination
- **Multi-Language Support**: Serve diverse communities with translated instructions
- **Mobile App**: Native iOS/Android applications for on-the-go access
- **IoT Integration**: Connect with smart home devices for automated preparedness
- **Government Partnerships**: Integrate with official emergency alert systems
- **Accessibility**: Voice commands, screen reader optimization, simplified interfaces

---

## 🔬 Technical Highlights

### Why This Stack?
- **FastAPI**: Async support, automatic API documentation, type safety
- **React + Vite**: Modern development experience, fast hot reload, optimized builds
- **scikit-learn**: Proven ML algorithms, easy to extend and productionize
- **Gemini API**: Free tier access, excellent instruction-following capabilities

### Architecture Decisions
- **Dual Frontend Approach**: React for advanced features, simple HTML for quick deployment
- **Graceful Degradation**: System works even if ML models or LLM API are unavailable
- **Modular Design**: Rule engine, ML models, and LLM rewriter are independently testable
- **API-First**: Backend can serve web, mobile, or third-party integrations

---

## 📈 Impact & Use Cases

### Individual Users
- Personal emergency preparedness planning
- Real-time evacuation guidance during emergencies
- Understanding personal risk profile and preparedness level

### Communities
- Neighborhood emergency coordination
- Community center preparedness workshops
- School emergency planning

### Organizations
- Corporate emergency response planning
- Healthcare facility evacuation procedures
- Government emergency management tools

---

## 🔒 Security & Privacy

- **API Keys**: Stored in `.env` file (never committed to git)
- **No User Data Storage**: All processing is stateless
- **Open Source**: Transparent, auditable codebase
- **FEMA/Red Cross Guidelines**: All rules sourced from official, trusted sources

---

## 📚 Documentation

- **[DEVELOPER.md](DEVELOPER.md)** - Technical documentation, API reference, setup guide
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed installation and configuration
- **[TESTING_GUIDE.md](TESTING_GUIDE.md)** - How to test all features
- **[REACT_SETUP.md](REACT_SETUP.md)** - React frontend setup and troubleshooting

---

## 🤝 Contributing

This is currently a personal project, but contributions and feedback are welcome! Areas for improvement:
- Additional hazard types
- Enhanced ML models
- UI/UX improvements
- Documentation
- Testing

---

## 📄 License

This project is provided as-is for educational and demonstration purposes.

---

## 🙏 Acknowledgments

- **FEMA Ready.gov** - Source of universal preparedness guidelines
- **American Red Cross** - Source of hazard-specific safety rules
- **Google Gemini** - Free-tier AI API for instruction enhancement
- **Open Source Community** - FastAPI, React, scikit-learn, and all supporting libraries

---

## 📞 Contact & Links

- **GitHub Repository**: [Your GitHub URL]
- **Demo Video**: [Add your demo link here]
- **Portfolio**: [Your portfolio link]

---

<div align="center">

**Built with ❤️ to help communities prepare for emergencies**

*EvacGen - Because when disaster strikes, clarity saves lives.*

</div>
