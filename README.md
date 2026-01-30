#🎓 Student Database Management System
##📌 Project Overview

Managing student records efficiently is a core requirement for educational institutions. Manual systems are error-prone, time-consuming, and difficult to scale.
This project is a web-based Student Database Management System built using Python and Flask, designed to perform secure CRUD operations with role-based access control.
It serves as a real-world database management solution for maintaining student information in a structured, reliable, and user-friendly manner.

--------------------------------------------------------------------------------
##🗂️ Database Structure

The system uses an SQLite relational database with the following schema:

Column Name	Description
roll_no	Unique student identifier
name	Student name
batch	Academic batch
age	Student age
course	Enrolled course

----------------------------------------------------------------------------------
##⚙️ Technologies & Tools

**Programming Language**: Python 3
**Backend Framework**: Flask
**Database**: SQLite
**Frontend**: HTML, CSS
**Authentication**: Flask Sessions
**Data Export**: CSV (Excel-compatible)
**Version Control**: Git & GitHub
**IDE**: Visual Studio Code

-----------------------------------------------------------------------------------
##🔄 Workflow

 1. User/Admin authentication via login system
 2. Role-based dashboard rendering
 3. Admin performs add, modify, and delete operations
 4. User views and searches student data
 5. Data stored and retrieved from SQLite database
 6. Optional export of records to Excel (CSV)
 7. Flash messages provide validation and status feedback

----------------------------------------------------------------------------------
##🚀 How to Run the Project
   
      1️⃣ Install Python (3.10+ recommended)
      
      Check:
      py --version
      
      2️⃣ Install Flask
      py -m pip install flask
      
      3️⃣ Run the App
      py app.py
      
      4️⃣ Open in Browser
      http://127.0.0.1:5000

-------------------------------------------------------------------------------------------      

🔐 Login Credentials
---------------------------------
    Role |Username |	Password|
   ------|---------|------------| 
    Admin|Admin	   | admin@st   |
    User |User	   | user@st    |
   ------|---------|------------|
---------------------------------

👤 Author

Rohini R
Final Year Engineering Student (YOP 2026)