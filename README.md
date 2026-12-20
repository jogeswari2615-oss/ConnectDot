# ConnectDot – AI-Powered Career Development Platform

ConnectDot is a full-stack career development platform designed to help students improve their technical skills, explore career opportunities, and prepare for placements. It brings learning, career guidance, assessments, and AI-powered assistance together in one platform.

## 🚀 Features

### 👤 User Authentication & Profile
- User registration and login
- Personal profile management
- User-specific career information

### 📚 Learning & Skill Development
- Explore technical courses
- Take assessments and evaluate knowledge
- Discover learning opportunities

### 💼 Career & Job Guidance
- Explore career paths in India and abroad
- Discover job opportunities based on skills
- Get guidance for career development

### 🤖 AI Chat Assistant
- AI-powered conversational assistant
- Integrated with Ollama using the Qwen2.5 model
- Helps users with programming, learning, and career-related questions

### 📄 ResumeIQ – AI Resume Analyzer
- Integrated ResumeIQ application for resume analysis
- Upload PDF resumes
- Analyze resumes against a target job role and job description
- View job match scores
- Identify matched and missing skills
- Receive career insights and improvement suggestions

### 🌐 Community Features
- Technical content and reels
- Community interaction
- Explore and share learning-related content

## 🛠️ Technologies Used

**Frontend**
- React.js
- HTML
- CSS
- JavaScript
- Bootstrap

**Backend**
- Python
- Django
- Django REST Framework

**Database**
- MySQL

**AI Integration**
- Ollama
- Qwen2.5 LLM

**ResumeIQ Technologies**
- React.js
- Flask
- SQLite
- PyMuPDF

**Tools**
- Git
- GitHub
- VS Code
- Postman

## 📂 Project Structure

```text
ConnectDot/
│
├── frontend/
│   ├── public/
│   └── src/
│       ├── App.js
│       ├── App.css
│       ├── index.js
│       └── index.css
│
├── backend/
│   ├── manage.py
│   ├── project/
│   └── application/
│
└── README.md
```

*Note: The folder names above are illustrative. Your actual project may use different names.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jogeswari2615-oss/ConnectDot.git
cd ConnectDot
```

### 2. Backend Setup

Navigate to the Django backend folder:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run database migrations:

```bash
python manage.py migrate
```

Start the Django server:

```bash
python manage.py runserver
```

Backend URL: `http://127.0.0.1:8000/`

### 3. Frontend Setup

Open another terminal and navigate to the React frontend folder:

```bash
cd frontend
npm install
npm start
```

Frontend URL: `http://localhost:3000/`

*Use the actual frontend and backend folder names from your repository.*

### 4. AI Chat Assistant Setup

Make sure Ollama is installed and running. Download the model:

```bash
ollama pull qwen2.5:3b
```

Start Ollama if it is not already running:

```bash
ollama serve
```

### 5. ResumeIQ Setup

ResumeIQ is integrated into ConnectDot through an iframe and runs as a separate application.

Start its Flask backend:

```bash
cd backend
python app.py
```

Start its React frontend in another terminal:

```bash
npm install
npm run dev
```

ResumeIQ frontend: `http://localhost:5173/`

ResumeIQ backend: `http://127.0.0.1:5000/`

Make sure both ResumeIQ services are running to access the Resume Analysis section inside ConnectDot.

## 🔄 Application Workflow

1. Users register and log in to ConnectDot.
2. They explore courses, assessments, and career opportunities.
3. The AI assistant provides learning and career-related support.
4. Users access ResumeIQ through the Resume Analysis section.
5. They upload their resumes and compare them against job descriptions.
6. ResumeIQ generates match scores, skill analysis, and career insights.

## 🎯 Project Objective

The main objective of ConnectDot is to provide students with a centralized platform for career development by combining technical learning, career exploration, AI assistance, and resume analysis.

## 🔮 Future Enhancements

- Personalized AI-based career recommendations
- Advanced job recommendation system
- More learning resources and assessments
- Improved resume optimization
- Real-time placement preparation tools

## 👩‍💻 Developed By

**Jogeswari C A**

Computer Science and Engineering Student

GitHub: [jogeswari2615-oss](https://github.com/jogeswari2615-oss)

---

*ConnectDot – Learn, Explore, Analyze, and Grow.*
