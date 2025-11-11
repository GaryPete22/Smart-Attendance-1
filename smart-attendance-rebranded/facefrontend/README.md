# Smart Attendance

A modern and efficient attendance management system featuring facial recognition technology to streamline student tracking and reporting.

## 🎨 Branding & Design

**Color Palette:**
- **Primary Blue** (#2563EB) - Trust and professionalism for main UI elements
- **Secondary Green** (#10B981) - Success states and positive indicators
- **Accent Orange** (#F59E0B) - Highlights and important notifications
- **Clean Backgrounds** - White (#FFFFFF) and light gray (#F9FAFB)
- **Dark Text** (#1F2937) - Optimal readability

**Typography:**
- Font Family: Inter, Figtree, Montserrat
- Professional, clean, and modern design language

## ✨ Features

- **Facial Recognition**: AI-powered face recognition for automated attendance tracking
- **Real-time Attendance**: Instant attendance marking with live camera feed
- **Period-wise Tracking**: Track attendance for different class periods
- **Student Management**: Add, enroll, and manage student records
- **Admin Dashboard**: Comprehensive dashboard with analytics and reports
- **Modern UI**: Clean, professional interface with intuitive navigation

## 🛠 Tech Stack

- **Frontend**: React + Vite
- **Styling**: TailwindCSS with custom color palette
- **Backend**: Node.js + Express
- **Database**: MongoDB
- **Face Recognition**: Python-based face recognition API

## Getting Started

### Prerequisites

- Node.js (v14 or higher)
- Python 3.8+
- MongoDB

### Installation

1. Install frontend dependencies:
```bash
cd facefrontend
npm install
```

2. Install backend dependencies:
```bash
cd server
npm install
```

3. Install Python dependencies:
```bash
cd python-face-api
pip install -r requirements.txt
```

### Running the Application

1. Start the MongoDB database

2. Start the backend server:
```bash
cd server
node server.js
```

3. Start the Python face recognition API:
```bash
cd python-face-api
python recognize_api.py
```

4. Start the frontend:
```bash
cd facefrontend
npm run dev
```

## Features Overview

### Admin Panel
- Dashboard with attendance statistics
- Add and manage students
- View enrolled students
- Period-wise attendance tracking
- Manual attendance entry

### Facial Recognition
- Real-time face detection
- Student enrollment with face capture
- Automatic attendance marking

## 📊 Features Overview

### Admin Panel
- Dashboard with attendance statistics and analytics
- Add and manage students with face enrollment
- View enrolled students with search functionality
- Period-wise attendance tracking and reports
- Manual attendance entry option

### Facial Recognition System
- Real-time face detection with live camera feed
- Student enrollment with face capture
- Automatic attendance marking
- High accuracy recognition system

## 🎯 Application Architecture

```
Smart Attendance/
├── facefrontend/     # React + Vite frontend application
├── server/           # Node.js + Express backend API
└── python-face-api/  # Python face recognition service
```

## 📝 License

© 2025 **Smart Attendance** - Powered by AI & Machine Learning

---

**Smart Attendance** - Intelligent attendance management made simple.
