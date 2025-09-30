# AnchorzUp - URL Shortener

A professional URL shortening service that transforms long web addresses into short, manageable links. Built with Flask and featuring a modern, responsive interface.

## ✨ Features

- **URL Shortening**: Convert long URLs to short links
- **Smart Expiration**: Custom expiration times (1 min to 5 hours) or 24h default
- **Click Tracking**: Real-time click statistics
- **QR Code Generation**: Generate and download QR codes
- **Link Management**: View, copy, and delete shortened links
- **Responsive Design**: Works on desktop and mobile devices
- **Mobile Menu**: Hamburger menu for mobile access

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```

### 3. Access the Application
Open your browser and navigate to `http://localhost:5000`

## 📁 Project Structure

```
gk-urlshortener/
├── app.py                 # Main Flask application
├── requirements.txt      # Python dependencies
├── README.md             # This file
├── .gitignore            # Git ignore rules
├── static/
│   ├── style.css         # Main stylesheet
│   └── anchorzup-logo.svg
└── templates/
    └── index.html        # Main HTML template
```

## 🎯 Key Features

- **Clean URLs**: `http://localhost:5000/abc123` format
- **Real-time Stats**: Click tracking with live updates
- **QR Codes**: Generate and download QR codes
- **Mobile Responsive**: Hamburger menu for mobile devices
- **Professional UI**: Modern design with purple accent colors

## 🔧 Technology Stack

- **Backend**: Python 3.11+, Flask, SQLAlchemy
- **Database**: SQLite (auto-created)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **QR Codes**: qrcode library

## 🚀 Production Ready

The application is production-ready and can be deployed to:
- Heroku
- DigitalOcean
- AWS
- Any VPS with Python support

For deployment instructions, see the full documentation in the codebase.

