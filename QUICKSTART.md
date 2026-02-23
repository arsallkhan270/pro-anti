# Quick Start Guide for Expense Tracker

## Windows Users

1. **Navigate to project folder:**

   ```
   cd "c:\Users\DELL\OneDrive\Desktop\pro anti"
   ```

2. **Run the startup script:**

   ```
   start.bat
   ```

3. **Open your browser:**
   - Navigate to: `http://localhost:5000`

## macOS/Linux Users

1. **Navigate to project folder:**

   ```bash
   cd "c:\Users\DELL\OneDrive\Desktop\pro anti"
   ```

2. **Make script executable:**

   ```bash
   chmod +x start.sh
   ```

3. **Run the startup script:**

   ```bash
   ./start.sh
   ```

4. **Open your browser:**
   - Navigate to: `http://localhost:5000`

## Manual Setup (All Platforms)

1. **Create virtual environment:**

   ```bash
   python -m venv venv
   ```

2. **Activate it:**

   ```bash
   # Windows
   venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run application:**
   ```bash
   python run.py
   ```

## Default Test Account (or create your own)

You can either:

- **Create a new account** using the Register page
- **Use these credentials** (after running once):
  - Username: `testuser`
  - Password: `password123`

## First Steps After Login

1. Go to "Add Expense"
2. Create a few test expenses with different categories
3. Check the Dashboard to see your expenses listed
4. Click "Analytics" to view charts and trends

## Troubleshooting

- **Port 5000 already in use?** Edit `run.py` and change `port=5000` to another number
- **Module not found?** Run `pip install -r requirements.txt` again
- **Database issues?** Delete `expense_tracker.db` and restart the app

---

Enjoy tracking your expenses! 💰
