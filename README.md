#Project title
# 🚀 Data Redundancy Removal System

A Flask-based backend system that validates user data and prevents duplicate entries.

---

## Objective
To build a robust system that:
- Validates user input (name, email, phone)
- Detects and prevents duplicate records
- Cleans data (trim spaces, normalize email)
- Logs activities and errors

---

## Technologies Used
- **Python**
- **Flask** (Web Framework)
- **VS Code** (IDE)
- **Postman** (API Testing)

---

## Folder Structure
DATA-REDUNDANCY-REMOVAL-SYSTEM/
├── app.py                  # Main Flask application
├── validator.py            # Data validation logic
├── duplicate_checker.py    # Duplicate detection
├── data_saver.py           # Data persistence (future)
├── database.py             # Database logic (future)
├── requirements.txt
├── README.md
├── .env
└── venv/                   # Virtual environment
text---

## Installation Steps

1. Clone or download the project
2. Open the folder in VS Code
3. Create virtual environment:
   ```powershell
   python -m venv venv

4. Activate it:PowerShellvenv\Scripts\Activate
5. Install dependencies:PowerShellpip install -r requirements.txt


How to Run the Project
PowerShellpython app.py
Open your browser: http://127.0.0.1:5000

API Endpoints
Method,Endpoint,Description,Status
POST,/user,Create new user (with validation & duplicate check),✅
GET,/,Homepage,✅
GET,/scan,Duplicate scanner page,✅

Example Request Body:
JSON{
  "name": "Nicholas Okegbe",
  "email": "nicholaschukwudi42@gmail.com",
  "phone": "08066399858"
}

Screenshots
![Data redundancy folder on the local computer](image-5.png)
![open folder in vscode](image-6.png)
![virtual environment created](image-7.png)
![virtual environment activated](image-8.png)
![project structure created](image-9.png)
![first flask app created](image-10.png)
![flast app running](image-11.png)
![flask app running on the browser](image-12.png)
![create mongodb database](image-13.png)
![connection string](image-14.png)
![connect flask to mongodb](image-15.png)
![validation created](image-16.png)
![duplicate detection created](image-17.png)
![data saver created](image-18.png)
![test using postman](image-19.png)
![app.py running](image-1.png)
![postman first send success](image-2.png)
![second send duplicate](image-3.png)
![improve the project](image-4.png)
![ec2 instance](image-20.png)
![connected to the server using mobaxterm](image-21.png)
![flask app running in the server](image-22.png)
![flask app running in the browser](image-23.png)


Future Improvements

Connect data_saver.py for file storage
Add proper database (SQLite / PostgreSQL)
User listing endpoint (GET /users)
Advanced duplicate checking using file hashing
Authentication & security
Frontend UI


Made with ❤️ by Nicholas Okegbe