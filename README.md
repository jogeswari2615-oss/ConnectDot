# ConnectDot – AI-Powered Career Development Platform

ConnectDot is a full-stack career development platform designed to help students improve their technical skills, evaluate their knowledge, explore career opportunities, and prepare for placements through an integrated learning and career environment.

The platform brings together learning resources, assessments, career exploration, an AI-powered chat assistant, and AI-based resume analysis.

## Features

### 1. User Authentication
- User registration and login.
- Personal profile management.

### 2. Course Enrollment
- Browse available courses.
- Enroll in courses.
- Explore learning opportunities.

### 3. Assessment Module
- Attend technical assessments.
- Evaluate assessment performance.
- Track learning progress.

### 4. Career and Job Exploration
- Explore job opportunities.
- Discover career paths.
- Connect assessment performance with career preparation.

### 5. AI Chat Assistant
- AI-powered conversational assistant.
- Career and technical learning support.
- Integrated using Ollama and the Qwen 2.5 model.

### 6. Technical Reels
- Reels-style technical learning interface.
- Explore technical content.

### 7. ResumeIQ – AI Resume Analysis
ConnectDot integrates ResumeIQ as a separate resume analysis application.

ResumeIQ provides:
- PDF resume upload and text extraction.
- Resume analysis against job descriptions.
- Job match score.
- Matched and missing skill identification.
- Career insights and improvement suggestions.

**Note:** ResumeIQ is maintained as a separate project and integrated into ConnectDot through an iframe.

## Technologies Used

### ConnectDot Frontend
- React.js
- JavaScript
- HTML5
- CSS3
- Axios

### ConnectDot Backend
- Python
- Django
- REST API

### Database
- MySQL

### AI Integration
- Ollama
- Qwen 2.5 LLM

### Integrated ResumeIQ Application
- React.js
- Vite
- Python
- Flask
- SQLite
- PyMuPDF

## Project Architecture

ConnectDot and ResumeIQ operate as separate applications with independent frontend and backend services.

## Installation and Setup

### ConnectDot Frontend

```bash
npm install
npm start
```

### ConnectDot Backend

```bash
python manage.py runserver
```

### ResumeIQ Frontend

```bash
npm install
npm run dev
```

### ResumeIQ Backend

```bash
cd backend
python -m venv venv
pip install -r requirements.txt
python app.py
```

Activate the Python virtual environment before installing and running the ResumeIQ backend.

**Note:** The commands and paths should be adjusted to match the actual project folder structure. All four services must be running for the complete local integration to work.

## Future Enhancements

- Advanced AI-based career recommendations.
- More intelligent job matching.
- Enhanced student performance analytics.
- Additional AI-powered career preparation tools.
- Cloud deployment and production integration.

## Author

**Jogeswari C.A.**

Computer Science and Engineering Student

Interested in Full Stack Development, Artificial Intelligence, Machine Learning, and Software Engineering.

---

**ConnectDot – Learn. Assess. Explore. Grow.**
