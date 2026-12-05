# FinTrack

FinTrack is a full-stack personal finance and expense tracker application. It allows users to track their expenses, manage budgets, and visualize their financial data through an interactive and beautiful glassmorphism-themed dark mode UI.

## 🚀 Features

- **Interactive Dashboard:** View a summary of your financial health, including total expenses, budgets, and visual charts.
- **Transaction Management:** Full CRUD (Create, Read, Update, Delete) capabilities for your financial transactions.
- **Budget Tracking:** Set and monitor budgets across different categories.
- **Data Visualization:** Beautiful charts powered by Recharts to easily understand spending habits (e.g., Expense Pie Charts).
- **Modern UI/UX:** A sleek, responsive, glassmorphism-themed dark mode design built with Tailwind CSS.

## 🛠️ Tech Stack

### Frontend
- **Framework:** React 19 (via Vite)
- **Styling:** Tailwind CSS v4
- **Routing:** React Router v7
- **Charts:** Recharts
- **HTTP Client:** Axios

### Backend
- **Framework:** Django 5
- **API:** Django REST Framework (DRF)
- **Database:** SQLite3
- **CORS:** django-cors-headers

## 📁 Project Structure

```text
fintrack/
├── backend/               # Django application
│   ├── api/               # API endpoints, models, serializers, views
│   ├── fintrack_backend/  # Main Django project settings
│   ├── manage.py          # Django entry point
│   ├── requirements.txt   # Python dependencies
│   └── seed_data.py       # Script to populate initial database data
└── frontend/              # React application
    ├── src/
    │   ├── components/    # Reusable UI components & Charts
    │   ├── pages/         # Page components (Dashboard, Transactions, Budgets)
    │   ├── App.jsx        # Main React component
    │   └── main.jsx       # React entry point
    ├── package.json       # Node.js dependencies
    └── vite.config.js     # Vite configuration
```

## ⚙️ Setup and Installation

### Prerequisites
- Python 3.10+
- Node.js 18+
- npm (Node Package Manager)

### Backend Setup
1. Open a terminal and navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install the Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run database migrations:
   ```bash
   python manage.py migrate
   ```
5. (Optional) Seed the database with sample data:
   ```bash
   python seed_data.py
   ```
6. Start the Django development server:
   ```bash
   python manage.py runserver
   ```
   The backend API will run on `http://127.0.0.1:8000/`.

### Frontend Setup
1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install the Node.js dependencies:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```
   The frontend app will be available at `http://localhost:5173/`.

## 📖 Usage

1. Ensure both the backend and frontend development servers are running.
2. Open your browser and navigate to `http://localhost:5173/`.
3. Use the application to manage your personal finances!
