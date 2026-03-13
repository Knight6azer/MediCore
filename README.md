# MediCore — AI-Powered Healthcare Dashboard

> **A full-stack clinic management system with a premium dark SaaS dashboard UI, role-based access, appointment scheduling, health analytics, and an AI symptom checker.**

---

## 🖥️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask, Flask-Login |
| Database | MongoDB (via PyMongo) |
| Frontend | Jinja2 Templates, Vanilla CSS (dark design system), Chart.js |
| Auth | Session-based with Flask-Login, bcrypt password hashing |

---

## 👥 User Roles

| Role | Access |
|---|---|
| **Patient** | Book/cancel/reschedule appointments, view health dashboard, AI symptom checker |
| **Doctor** | View today's schedule, appointment history, weekly chart |
| **Receptionist** | Manage all appointments, manage doctors (add/edit/delete), system overview |

---

## 📁 Project Structure

```
medicore/
├── app.py                  # Flask app entry point, routes, context processor
├── config.py               # Environment config (MONGO_URI, SECRET_KEY)
├── database.py             # MongoDB connection
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
│
├── models/
│   ├── user.py             # User model (patient, doctor, receptionist)
│   ├── doctor.py           # Doctor profile model
│   └── appointment.py      # Appointment schema documentation
│
├── routes/
│   ├── auth.py             # Login, register, logout
│   ├── doctors.py          # Doctor CRUD (receptionist only)
│   └── appointments.py     # Book, cancel, reschedule, list endpoints
│
├── utils/
│   └── scheduler.py        # Slot generation & double-booking prevention
│
├── static/
│   ├── css/style.css       # Full dark SaaS design system
│   └── js/main.js          # Global JS utilities
│
└── templates/
    ├── base.html                   # Shared layout: sidebar + navbar
    ├── login.html                  # Split-screen dark login
    ├── register.html               # Patient registration
    ├── patient_dashboard.html      # Health stats, appointments, AI checker, chart
    ├── doctor_dashboard.html       # Schedule, stats, weekly chart
    ├── receptionist_dashboard.html # System overview, all appointments, charts
    ├── book_appointment.html       # Doctor + date + slot picker
    ├── manage_doctors.html         # Doctor CRUD table + modals
    └── schedule.html               # Schedule placeholder
```

---

## ⚡ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/xenithic/accidental-programmers_TechBlitz26.git
cd accidental-programmers_TechBlitz26
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
```bash
copy .env.example .env       # Windows
# cp .env.example .env       # macOS/Linux
```

Edit `.env`:
```env
MONGO_URI=mongodb+srv://<user>:<password>@<cluster>.mongodb.net/<dbname>?retryWrites=true&w=majority
SECRET_KEY=your_random_secret_key_here
```

### 5. Run the application
```bash
python app.py
```

Open `http://127.0.0.1:5000`

---

## 🔑 Default Accounts

On first run, the app auto-creates these staff accounts:

| Role | Email | Password |
|---|---|---|
| Receptionist | `receptionist@clinic.com` | `admin123` |
| Doctor | `doctor1@clinic.com` | `doctor123` |

> **Note:** Patients self-register via the Register page.

---

## 🌐 API Endpoints

### Auth
| Method | Endpoint | Description |
|---|---|---|
| GET/POST | `/auth/login` | Login |
| GET/POST | `/auth/register` | Patient registration |
| GET | `/auth/logout` | Logout |

### Appointments
| Method | Endpoint | Description |
|---|---|---|
| GET/POST | `/appointments/book` | Book an appointment |
| GET | `/appointments/my` | Patient's own appointments |
| GET | `/appointments/doctor` | Doctor's appointments |
| GET | `/appointments/all` | All appointments (receptionist) |
| POST | `/appointments/cancel/<id>` | Cancel an appointment |
| POST | `/appointments/reschedule/<id>` | Reschedule an appointment |
| GET | `/appointments/available-slots/<doctor_id>/<date>` | Get available time slots |

### Doctors (Receptionist only)
| Method | Endpoint | Description |
|---|---|---|
| GET | `/doctors/` | List all doctors |
| POST | `/doctors/add` | Add a new doctor |
| PUT | `/doctors/<id>` | Update doctor profile |
| DELETE | `/doctors/<id>` | Delete doctor |

---

## 🤖 AI Symptom Checker

The patient dashboard includes a client-side **AI Symptom Checker**:
- User types symptoms (e.g., *"chest pain"*, *"headache"*, *"skin rash"*)
- Maps to the appropriate specialist (cardiologist, neurologist, dermatologist, etc.)
- 20+ symptom categories supported — runs fully in the browser, no external API

---

## 🎨 UI Design System

| Token | Value |
|---|---|
| Background | `#0F172A` |
| Card | `#1E293B` |
| Accent Blue | `#6366F1` |
| Accent Green | `#22C55E` |
| Accent Orange | `#F97316` |
| Text Primary | `#E2E8F0` |
| Text Secondary | `#94A3B8` |
| Border | `#334155` |

---

## 📊 Dashboard Features

- **Patient**: Health vitals (mock), upcoming appointments table, weekly activity chart, AI symptom checker
- **Doctor**: Today's patients schedule, total patient count, weekly bar chart
- **Receptionist**: System-wide appointment table with filter tabs, doughnut status chart, daily trend chart

---

## 🔒 Security

- Passwords hashed with `werkzeug.security` (PBKDF2-HMAC-SHA256)
- All routes protected with `@login_required`
- Role enforcement on every sensitive endpoint (403 on violation)
- `SECRET_KEY` and `MONGO_URI` loaded strictly from environment (never hardcoded)
- `.env` excluded from version control via `.gitignore`