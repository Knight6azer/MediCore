from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from flask_login import LoginManager, login_required, current_user
from datetime import datetime

from config import Config
from models.user import User
from routes.auth import auth_bp
from routes.doctors import doctors_bp
from routes.appointments import appointments_bp

app = Flask(__name__)
app.config.from_object(Config)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.get_by_id(user_id)

# ── Inject current date into all templates ───────────
@app.context_processor
def inject_now():
    return {'now': datetime.now().strftime('%A, %d %B %Y')}

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(doctors_bp, url_prefix='/doctors')
app.register_blueprint(appointments_bp, url_prefix='/appointments')

@app.route('/')
def index():
    if current_user.is_authenticated:
        safe_role = str(current_user.role).strip().lower() if current_user.role else ''
        if safe_role == 'patient':
            return redirect(url_for('patient_dashboard'))
        elif safe_role == 'doctor':
            return redirect(url_for('doctor_dashboard'))
        elif safe_role == 'receptionist':
            return redirect(url_for('receptionist_dashboard'))
    return redirect(url_for('auth.login'))

@app.route('/dashboard/patient')
@login_required
def patient_dashboard():
    if current_user.role != 'patient':
        return "Unauthorized", 403
    return render_template('patient_dashboard.html')

@app.route('/dashboard/doctor')
@login_required
def doctor_dashboard():
    if current_user.role != 'doctor':
        return "Unauthorized", 403
    return render_template('doctor_dashboard.html')

from database import db

@app.route('/dashboard/receptionist')
@login_required
def receptionist_dashboard():
    if current_user.role != 'receptionist':
        return "Unauthorized", 403

    doctors_count = db.users.count_documents({'role': 'doctor'})

    today_date = datetime.now().strftime('%Y-%m-%d')
    appointments_today = db.appointments.count_documents({
        'date': today_date,
        'status': {'$ne': 'cancelled'}
    })

    return render_template('receptionist_dashboard.html',
                           doctors_count=doctors_count,
                           appointments_today=appointments_today)


# ── Profile & Settings ────────────────────────────────
@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')

@app.route('/profile/update', methods=['POST'])
@login_required
def profile_update():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()

    if not name or not email:
        flash('Name and email are required.', 'danger')
        return redirect(url_for('profile'))

    # Check if email is already taken by another user
    existing = User.get_by_email(email)
    if existing and existing.id != current_user.id:
        flash('That email address is already in use.', 'warning')
        return redirect(url_for('profile'))

    User.update_profile(current_user.id, name, email)
    flash('Profile updated successfully.', 'success')
    return redirect(url_for('profile'))

@app.route('/profile/change-password', methods=['POST'])
@login_required
def change_password():
    current_pw = request.form.get('current_password', '')
    new_pw = request.form.get('new_password', '')
    confirm_pw = request.form.get('confirm_password', '')

    if not current_user.check_password(current_pw):
        flash('Current password is incorrect.', 'danger')
        return redirect(url_for('profile'))

    if len(new_pw) < 6:
        flash('New password must be at least 6 characters.', 'warning')
        return redirect(url_for('profile'))

    if new_pw != confirm_pw:
        flash('New passwords do not match.', 'danger')
        return redirect(url_for('profile'))

    User.change_password(current_user.id, new_pw)
    flash('Password changed successfully.', 'success')
    return redirect(url_for('profile'))


def init_staff_accounts():
    # Create default receptionist if not exists
    if not User.get_by_email('receptionist@clinic.com'):
        User.create(
            name='System Receptionist',
            email='receptionist@clinic.com',
            password='admin123',
            role='receptionist'
        )
        print("Initialized default receptionist account.")

    # Create default doctor if not exists
    if not User.get_by_email('doctor1@clinic.com'):
        User.create(
            name='System Doctor',
            email='doctor1@clinic.com',
            password='doctor123',
            role='doctor'
        )
        print("Initialized default doctor account.")

# Run the initialization step
init_staff_accounts()

if __name__ == '__main__':
    app.run(debug=True)
