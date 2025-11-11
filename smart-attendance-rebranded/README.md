# 🎓 Smart Attendance

> **Intelligent attendance management powered by AI & Machine Learning**

A modern, efficient attendance management system featuring facial recognition technology to streamline student tracking and reporting. Built with a focus on user experience, reliability, and scalability.

## 🎨 Brand Identity

### Color Palette

Our professional color scheme is designed for trust, clarity, and positive user experience:

| Color | Hex Code | Usage |
|-------|----------|-------|
| **Primary Blue** | `#2563EB` | Main UI elements, primary actions, branding |
| **Secondary Green** | `#10B981` | Success states, positive indicators, confirmations |
| **Accent Orange** | `#F59E0B` | Highlights, important notifications, warnings |
| **Background Light** | `#F9FAFB` | Clean backgrounds, subtle sections |
| **Text Dark** | `#1F2937` | Primary text for optimal readability |

### Typography

- **Primary Font**: Inter
- **Secondary Fonts**: Figtree, Montserrat
- **Style**: Clean, professional, and modern

## ✨ Key Features

### 🔐 Admin Panel
- **Dashboard Analytics**: Real-time attendance statistics and insights
- **Student Management**: Easy add, edit, and manage student records
- **Search & Filter**: Quick student lookup and filtering options
- **Period-wise Tracking**: Organize attendance by class periods
- **Manual Entry**: Backup attendance entry option

### 👤 Facial Recognition
- **Real-time Detection**: Live camera feed for instant recognition
- **Face Enrollment**: Simple student face capture and registration
- **Auto Attendance**: Automated marking with high accuracy
- **AI-Powered**: Advanced machine learning algorithms

### 📊 Reporting & Analytics
- **Daily Reports**: View daily attendance summaries
- **Course-wise Stats**: Filter and analyze by course
- **Historical Data**: Access past attendance records
- **Export Options**: Download attendance reports

## 🛠 Technology Stack

```
Frontend:  React 19 + Vite + TailwindCSS
Backend:   Node.js + Express + MongoDB
AI/ML:     Python + Face Recognition Library
```

## 📁 Project Structure

```
smart-attendance-rebranded/
│
├── facefrontend/              # React Frontend Application
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── App.jsx           # Main app component
│   │   ├── App.css           # Global styles with color palette
│   │   └── ...
│   ├── public/               # Static assets
│   └── package.json          # Frontend dependencies
│
├── server/                    # Node.js Backend
│   ├── server.js             # Express server with API routes
│   └── package.json          # Backend dependencies
│
├── python-face-api/           # Face Recognition Service
│   ├── enroll.py             # Student enrollment endpoint
│   ├── recognize_api.py      # Face recognition endpoint
│   └── requirements.txt      # Python dependencies
│
└── README.md                 # This file
```

## 🚀 Getting Started

### Prerequisites

- Node.js (v14 or higher)
- Python 3.8+
- MongoDB
- Webcam/Camera device

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/GaryPete22/Smart-Attendance-.git
   cd smart-attendance-rebranded
   ```

2. **Install Frontend Dependencies**
   ```bash
   cd facefrontend
   npm install
   ```

3. **Install Backend Dependencies**
   ```bash
   cd ../server
   npm install
   ```

4. **Install Python Dependencies**
   ```bash
   cd ../python-face-api
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start MongoDB** (ensure MongoDB is running on your system)

2. **Start Backend Server** (Terminal 1)
   ```bash
   cd server
   node server.js
   ```
   Server runs on: `http://localhost:5001`

3. **Start Face Recognition API** (Terminal 2)
   ```bash
   cd python-face-api
   python recognize_api.py
   ```
   API runs on: `http://localhost:5000`

4. **Start Frontend** (Terminal 3)
   ```bash
   cd facefrontend
   npm run dev
   ```
   App runs on: `http://localhost:5173`

## 📖 Usage Guide

### For Administrators

1. **Login/Signup**: Access the admin panel through `/signin`
2. **Add Students**: Navigate to Add Students to enroll new students with face capture
3. **View Dashboard**: Monitor real-time attendance statistics
4. **Track Periods**: View period-wise attendance records
5. **Search Students**: Use the Enrolled Students page to search and manage records

### For Attendance Marking

1. Navigate to the main page (face recognition interface)
2. Ensure good lighting and proper camera positioning
3. Click "Recognize Face" to mark attendance
4. System automatically records attendance with timestamp

## 🎯 API Endpoints

### Backend Server (Port 5001)

- `POST /signup` - Admin registration
- `POST /signin` - Admin login
- `GET /api/students` - Fetch all students
- `POST /api/students` - Add new student
- `GET /api/attendance` - Fetch attendance records
- `POST /api/attendance` - Manual attendance entry
- `POST /api/periodwise-attendance` - Period-wise attendance

### Face Recognition API (Port 5000)

- `POST /enroll` - Enroll student face
- `POST /recognize` - Recognize face and return USN

## 🎨 Customization

The color palette is defined in `facefrontend/src/App.css`:

```css
:root {
  --primary-blue: #2563EB;
  --secondary-green: #10B981;
  --accent-orange: #F59E0B;
  --bg-light: #F9FAFB;
  --text-dark: #1F2937;
}
```

Modify these values to customize the theme.

## 🔒 Security Considerations

- Store sensitive credentials in environment variables
- Use HTTPS in production
- Implement rate limiting on APIs
- Secure MongoDB with authentication
- Validate all user inputs
- Use JWT tokens for session management (recommended enhancement)

## 🚧 Future Enhancements

- [ ] Export attendance to Excel/PDF
- [ ] Email notifications for absent students
- [ ] Mobile application support
- [ ] Multi-factor authentication
- [ ] Advanced analytics dashboard
- [ ] Cloud deployment support

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📝 License

© 2025 **Smart Attendance** - All Rights Reserved

Powered by AI & Machine Learning

---

**Built with ❤️ for educational institutions**

For questions or support, please open an issue on GitHub.
