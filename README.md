# Expense Tracker - Web Application Prototype

A simple yet functional expense management web application built with Flask, SQLAlchemy, and Bootstrap.

## 📋 Project Overview

This prototype demonstrates a basic web application for expense tracking with the following features:

- User authentication (registration & login)
- Add and view expense entries
- Categorize expenses
- Visual analytics with interactive charts
- Responsive web interface

## 🎯 Features Implemented

### A. Basic User Interface & Navigation

- ✅ Simple, responsive web interface using HTML, CSS, and Bootstrap 5
- ✅ Login page
- ✅ Registration page
- ✅ Dashboard page

### B. User Authentication (Basic)

- ✅ User registration with validation
- ✅ User login/logout
- ✅ Password hashing using Werkzeug
- ✅ Session management with Flask-Login

### C. Expense Management (Core Feature)

- ✅ Add expense entries with:
  - Date
  - Amount
  - Category (Food, Transport, Bills, Entertainment, Shopping, Health, Other)
  - Description (optional)
- ✅ View list of all user expenses
- ✅ Display total expense amount

### D. Database Integration

- ✅ SQLite database (no configuration needed)
- ✅ Database tables:
  - **Users**: user_id, username, email, password_hash, created_at
  - **Expenses**: expense_id, user_id, date, amount, category, description, created_at
- ✅ CRUD operations for expenses

### E. Basic Data Visualization

- ✅ Category-wise expense distribution (Pie chart)
- ✅ Monthly spending trend (Line chart)
- ✅ Interactive charts using Plotly.js

## 🛠️ Tech Stack

- **Backend**: Flask 2.3.2
- **Database**: SQLite (with SQLAlchemy ORM)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Authentication**: Flask-Login with Werkzeug password hashing
- **Charts**: Plotly.js for interactive visualizations
- **Python Version**: 3.7+

## 📁 Project Structure

```
CS619-Expense-Tracker-Prototype/
├── app/
│   ├── __init__.py           # Flask app initialization
│   ├── models.py              # Database models (User, Expense)
│   ├── routes.py              # Application routes/views
│   ├── templates/
│   │   ├── base.html          # Base template with navbar
│   │   ├── login.html         # Login page
│   │   ├── register.html      # Registration page
│   │   ├── dashboard.html     # Main dashboard
│   │   ├── add_expense.html   # Add expense form
│   │   └── analytics.html     # Analytics & charts page
│   └── static/
│       ├── css/               # Custom CSS (if needed)
│       └── js/                # Custom JavaScript (if needed)
├── run.py                     # Application entry point
├── requirements.txt           # Python dependencies
├── .gitignore                 # Git ignore file
└── README.md                  # This file
```

## 🚀 Installation & Setup

### 1. Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### 2. Clone & Navigate

```bash
cd "c:\Users\DELL\OneDrive\Desktop\CS619-Expense-Tracker-Prototype"
```

### 3. Create Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python run.py
```

The application will start on `http://localhost:5000`

## 📝 How to Use

### First Time Using the App:

1. **Register** a new account at `/register`
   - Enter username, email, and password
   - Confirm password and submit

2. **Login** at `/login`
   - Use the credentials you just created

3. **Add Expenses** on the Dashboard
   - Click "Add New Expense" button
   - Fill in: Date, Amount, Category, and optional Description
   - Submit to save

4. **View Expenses** on Dashboard
   - All your expenses are listed in a table
   - Shows date, category, amount, and description
   - Total expense amount displayed at the top

5. **View Analytics**
   - Click "Analytics" to see visual representations
   - Pie chart: shows expense distribution by category
   - Line chart: shows monthly spending trends
   - Summary statistics

6. **Logout**
   - Click "Logout" in the navigation bar

## 🗄️ Database Details

### Users Table

| Column        | Type        | Details          |
| ------------- | ----------- | ---------------- |
| id            | Integer     | Primary Key      |
| username      | String(80)  | Unique, Required |
| email         | String(120) | Unique, Required |
| password_hash | String(255) | Hashed password  |
| created_at    | DateTime    | Auto-timestamp   |

### Expenses Table

| Column      | Type        | Details                  |
| ----------- | ----------- | ------------------------ |
| id          | Integer     | Primary Key              |
| user_id     | Integer     | Foreign Key (Users)      |
| date        | Date        | Expense date             |
| amount      | Float       | Expense amount           |
| category    | String(50)  | Food/Transport/Bills/etc |
| description | String(255) | Optional notes           |
| created_at  | DateTime    | Auto-timestamp           |

## 🔐 Security Notes (For Production)

This prototype uses basic security. For production deployment, you should:

- Change `SECRET_KEY` in `app/__init__.py` to a secure random value
- Use HTTPS instead of HTTP
- Implement CSRF protection
- Add rate limiting on login attempts
- Use environment variables for sensitive data (.env file)
- Add more robust input validation

## 🎨 Customization

### Change Application Name

- Edit `{% block title %}` in templates
- Modify navbar brand in [base.html](app/templates/base.html)

### Add More Categories

- Edit the categories list in [routes.py](app/routes.py#L128)

### Change Colors

- Modify CSS variables in [base.html](app/templates/base.html#L13)

### Add Database Fields

- Modify models in [models.py](app/models.py)
- Update forms and templates accordingly

## 🐛 Troubleshooting

### Port 5000 Already in Use

```bash
python run.py
# Or specify a different port:
# Modify run.py: app.run(port=5001)
```

### Database Issues

```bash
# Delete the database and recreate it:
# Delete: instance/expense_tracker.db
# Then run the app again - new DB will be created automatically
```

### Import Errors

```bash
# Make sure all dependencies are installed:
pip install -r requirements.txt
```

## 📚 References

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://www.sqlalchemy.org/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)
- [Plotly.js Documentation](https://plotly.com/javascript/)

## 📌 Next Steps / Future Enhancements

The following features are planned for later phases:

- [ ] Expense editing and deletion
- [ ] Income tracking
- [ ] Advanced filtering and search
- [ ] Data export (CSV/Excel)
- [ ] Backup and restore functionality
- [ ] Budget setting and alerts
- [ ] Recurring expenses
- [ ] Receipt upload
- [ ] Machine learning predictions
- [ ] Multi-user accounts with sharing
- [ ] Mobile app
- [ ] Email notifications

## 📄 License

This is a prototype project for educational purposes.

## 👤 Author

Created as a prototyping phase assignment.

---

**Happy Expense Tracking!** 💰
