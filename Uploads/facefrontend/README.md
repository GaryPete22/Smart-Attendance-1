# Smart Attendance App

A modern and efficient attendance management system featuring facial recognition technology to streamline student tracking and reporting.

## Features

- **Facial Recognition**: AI-powered face recognition for automated attendance tracking
- **Real-time Attendance**: Instant attendance marking with live camera feed
- **Period-wise Tracking**: Track attendance for different class periods
- **Student Management**: Add, enroll, and manage student records
- **Admin Dashboard**: Comprehensive dashboard with analytics and reports
- **Modern UI**: Clean, professional blue and white themed interface

## Tech Stack

- **Frontend**: React + Vite
- **Styling**: TailwindCSS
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

## License

© 2025 Smart Attendance App - Powered by AI & Machine Learning
