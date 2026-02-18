# from collections import defaultdict
# import uuid
# from flask import Flask, get_flashed_messages, render_template, redirect, send_file, session, url_for, flash, request, jsonify
# from flask_migrate import Migrate
# from flask_sqlalchemy import SQLAlchemy
# import pandas as pd
# import pytz
# from flask import abort
# from sqlalchemy import and_, case, extract, func, or_
# import logging
# from logging.handlers import RotatingFileHandler
# from flask_jwt_extended import JWTManager, create_access_token, jwt_required,get_jwt_identity
# from flask_jwt_extended import jwt_required
# from dateutil.relativedelta import relativedelta
# from calendar import monthrange
# from datetime import datetime
# from sqlalchemy.exc import SQLAlchemyError
# from flask_login import UserMixin, LoginManager, login_user, login_required, logout_user, current_user
# from werkzeug.security import generate_password_hash, check_password_hash
# from datetime import date, datetime, timedelta, timezone
# from flask_mail import Mail, Message
# import os,re
# from flask_session import Session
# from datetime import datetime, timezone
# # from redis import Redis
# from pytz import timezone
# from sqlalchemy.orm import joinedload
# from apscheduler.schedulers.background import BackgroundScheduler
# from apscheduler.events        import EVENT_JOB_EXECUTED, EVENT_JOB_ERROR
# from pathlib import Path
# import tempfile, pytz

# ###
# from flask import Flask, render_template, request, flash, redirect, url_for
# from flask_sqlalchemy import SQLAlchemy
# from collections import defaultdict
# from datetime import datetime
# ##
# app = Flask(__name__)
# app.config['SECRET_KEY'] = 'your_secret_key_here'
# app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://acarsh_user:Acarsh%40123@127.0.0.1:3306/aaram_db'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# app.config['MAIL_SERVER'] = 'smtp-mail.outlook.com'
# app.config['MAIL_PORT'] = 587
# app.config['MAIL_USE_TLS'] = True       
# app.config['MAIL_USERNAME'] = 'leavemanagement@adroitent.com'  
# app.config['MAIL_PASSWORD'] = 'Adwelcome@123'  
# app.config['MAIL_DEFAULT_SENDER'] = ('Leave Management System', 'leavemanagement@adroitent.com')
# app.config['JWT_SECRET_KEY'] = 'super-secret-jwt-key'
# jwt = JWTManager(app)
# db = SQLAlchemy(app)
# if not os.path.exists('logs'):
#     os.mkdir('logs')

# file_handler = RotatingFileHandler('logs/app.log', maxBytes=5 * 1024 * 1024, backupCount=5)
# file_handler.setLevel(logging.INFO)

# formatter = logging.Formatter(
#     '[%(asctime)s] %(levelname)s in %(module)s: %(message)s'
# )
# file_handler.setFormatter(formatter)

# app.logger.addHandler(file_handler)
# app.logger.setLevel(logging.INFO)
# app.logger.info('Application startup')
# migrate = Migrate(app, db)
# mail = Mail(app)
# login_manager = LoginManager(app)
# login_manager.login_view = 'login'
# app.config['SESSION_TYPE'] = 'filesystem'
# app.config['SESSION_PERMANENT'] = False
# app.config['SESSION_USE_SIGNER'] = True
# # app.config['SESSION_REDIS'] = Redis(host='localhost', port=6379)
# Session(app)
# employee_reporting_managers = db.Table('employee_reporting_managers',
#     db.Column('employee_id', db.Integer, db.ForeignKey('employee.id'), primary_key=True),
#     db.Column('manager_id', db.Integer, db.ForeignKey('employee.id'), primary_key=True)
# )
# employee_skills = db.Table('employee_skills',
#     db.Column('employee_id', db.Integer, db.ForeignKey('employee.id'), primary_key=True),
#     db.Column('skill_id',    db.Integer, db.ForeignKey('skill.id'),    primary_key=True)
# )
 
# class Skill(db.Model):
#     id   = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), unique=True, nullable=False)
# class Employee(db.Model, UserMixin):
#     id = db.Column(db.Integer, primary_key=True)
#     employee_id = db.Column(db.String(10), unique=True, nullable=False)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(255), unique=True, nullable=False)
#     password_hash = db.Column(db.String(255), nullable=True)
#     #Key Cloak
#     keycloak_id = db.Column(db.String(255), unique=True, nullable=True)
#     auth_provider = db.Column(db.String(50), default="local")
#     #Key Cloak
#     role = db.Column(db.String(50), nullable=False)
#     designation = db.Column(db.String(100))
#     date_of_joining = db.Column(db.Date)
#     leaves_taken = db.Column(db.Integer, default=0)
#     region= db.Column(db.String(255), nullable=True)
#     reporting_manager_id = db.Column(db.Integer, db.ForeignKey('employee.id'))  
#     skills = db.relationship('Skill', secondary=employee_skills, backref='employees')
#     reporting_manager = db.relationship('Employee', remote_side=[id], backref='subordinates')
#     reporting_managers = db.relationship('Employee',
#         secondary=employee_reporting_managers,
#         primaryjoin=(employee_reporting_managers.c.employee_id == id),
#         secondaryjoin=(employee_reporting_managers.c.manager_id == id),
#         backref='reportees'
#     )
#     active = db.Column(db.Boolean, default=True)
#     password_reset_token = db.Column(db.String(36), nullable=True)
#     token_created_at = db.Column(db.DateTime, nullable=True) 
# # cd /home/vmahesh/leave_management
#     assignments = db.relationship('EmployeeProjectAssignment', backref='employee')

#     def set_password(self, password):
#         """Hashes the password."""
#         self.password_hash = generate_password_hash(password)

#     def check_password(self, password):
#         """Checks if the given password matches the hash."""
#         return check_password_hash(self.password_hash, password)
    
#     def generate_reset_token(self):
#         self.password_reset_token = str(uuid.uuid4())
#         from datetime import datetime, timezone
#         self.token_created_at = datetime.utcnow().replace(tzinfo=timezone.utc)
#     @property
#     def is_active(self):
#         return self.active if self.active is not None else True
#     @property
#     def status(self):
#         active_value = self.active if self.active is not None else True
#         return "Active" if active_value else "Deactivated"

#     def __repr__(self):
#         return f'<Employee {self.name}>'

# class LeaveRequest(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
#     leave_type = db.Column(db.String(50), nullable=False)
#     start_date = db.Column(db.Date, nullable=False)
#     end_date = db.Column(db.Date, nullable=False)
#     reason = db.Column(db.String(1000))
#     client = db.Column(db.String(100), nullable=True)
#     status = db.Column(db.String(50), default='Pending')
#     rejection_reason = db.Column(db.String(255), nullable=True)
#     manager_id = db.Column(db.Integer, nullable=True)

#     employee = db.relationship('Employee', backref='leave_requests')

#     def __repr__(self):
#         return f'<LeaveRequest {self.id}>'
# # Not getting rejected 
# # leaves column in view timesheets
# class Attendance(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
#     date = db.Column(db.Date, nullable=False)
#     is_present = db.Column(db.Boolean, default=True)

#     def __repr__(self):
#         return f'<Attendance {self.employee_id} on {self.date}>'
 
# class Timesheet(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
#     date = db.Column(db.Date, nullable=False)
#     client = db.Column(db.String(100), nullable=True)
#     project = db.Column(db.String(100), nullable=True)
#     hours_worked = db.Column(db.Float, nullable=True)
#     remarks = db.Column(db.String(255), nullable=True)
#     submitted_date = db.Column(db.Date, default=datetime.now)
#     status = db.Column(db.String(10), default='Pending')
#     allow_editing = db.Column(db.Boolean, default=False)
#     manager_remarks = db.Column(db.String(255))
#     employee = db.relationship('Employee', backref='timesheets')
#     is_draft = db.Column(db.Boolean, default=False)
#     last_modified = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
#     def __repr__(self):
#         return f"<Timesheet {self.date} - {self.employee.name}>"
# class BackfillPermission(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
#     month = db.Column(db.Integer, nullable=False)
#     year = db.Column(db.Integer, nullable=False)
#     enabled_by = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
#     enabled_at = db.Column(db.DateTime, nullable=False)
#     is_active = db.Column(db.Boolean, default=True)
    
#     employee = db.relationship('Employee', foreign_keys=[employee_id])
#     enabled_by_user = db.relationship('Employee', foreign_keys=[enabled_by])

# class FinalizedMonthlyHours(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
#     year = db.Column(db.Integer, nullable=False)
#     month = db.Column(db.Integer, nullable=False)
#     manually_updated= db.Column(db.Boolean, default=False)
#     finalized_hours = db.Column(db.Float, nullable=False)

#     __table_args__ = (db.UniqueConstraint('employee_id', 'year', 'month', name='_emp_month_final_uc'),)



# ###################################################
# class Client(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False, unique=True)
#     description = db.Column(db.Text, nullable=True)
#     is_active = db.Column(db.Boolean, default=True)
#     projects = db.relationship('Project', backref='parent_client', lazy=True)

# class Project(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     client_id = db.Column(db.Integer, db.ForeignKey('client.id'))
#     is_active = db.Column(db.Boolean, default=True)
#     employee_assignments = db.relationship('EmployeeProjectAssignment', backref='project')

# class EmployeeProjectAssignment(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'))
#     project_id = db.Column(db.Integer, db.ForeignKey('project.id'))

# class EmployeeClientAssignment(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
#     client_id = db.Column(db.Integer, db.ForeignKey('client.id'), nullable=False)
#     employee = db.relationship('Employee', backref='client_assignments')
#     client = db.relationship('Client', backref='employee_assignments')

# class Holiday(db.Model):
#     __tablename__ = 'holidays'
#     id = db.Column(db.Integer, primary_key=True)
#     date = db.Column(db.Date, nullable=False, unique=True)
#     name = db.Column(db.String(100), nullable=False)

# @app.errorhandler(403)
# def forbidden(e):
#     return render_template('403.html', message="You don't have permission to access this page."), 403
# # ------------------------------------------------------------------
# #  Scheduler: auto-approve on the 5th 00:10 IST + logging
# # ------------------------------------------------------------------
# IST       = pytz.timezone("Asia/Kolkata")
# FLAG_DIR  = Path(tempfile.gettempdir()) / "lms_auto_flags"
# FLAG_DIR.mkdir(parents=True, exist_ok=True)

# scheduler = BackgroundScheduler(timezone=IST)

# def _log_job_event(event):
#     if event.exception:
#         app.logger.error("Scheduler job crashed", exc_info=event.exception)
#     else:
#         app.logger.info("Scheduler job finished OK")

# scheduler.add_listener(_log_job_event,
#                        EVENT_JOB_EXECUTED | EVENT_JOB_ERROR)

# def _auto_approve_timesheets():
#     with app.app_context():
#         today = datetime.now(IST)
#         flag_path = FLAG_DIR / f"auto_approved_{today:%Y_%m}.flag"
#         if flag_path.exists():
#             return

#         start_month = datetime(today.year, today.month, 1, tzinfo=IST)
#         end_month   = (start_month.replace(day=28) + timedelta(days=4)).replace(day=1)

#         active_ids = [e.id for e in Employee.query.filter(Employee.active.is_(True))]
#         pending_ts = Timesheet.query.filter(
#             Timesheet.employee_id.in_(active_ids),
#             Timesheet.date >= start_month,
#             Timesheet.date < end_month,
#             Timesheet.status == "Pending",
#             Timesheet.is_draft.is_(False),
#             Timesheet.remarks != "Leave",
#         ).all()

#         for ts in pending_ts:
#             ts.status = "Approved"
#         db.session.commit()

#         flag_path.write_text(today.strftime("%Y-%m-%d %H:%M:%S"))
#         app.logger.info("[AUTO-APPROVAL] Approved %d timesheets for %s",
#                         len(pending_ts), today.strftime("%B %Y"))

# def send_email(to, subject, template, **kwargs):
#     """Send dynamic emails using Flask-Mail."""
#     msg = Message(subject, recipients=[to])
#     msg.html = render_template(template, **kwargs)
#     try:
#         mail.send(msg)
#         print(f"Email sent to {to}")
#         app.logger.info(f'Email sent to {to}')
#     except Exception as e:
#         print(f"Error sending email: {e}")
#         app.logger.info(f"Error sending email: {e}")

# @login_manager.user_loader
# def load_user(user_id):
#     return Employee.query.get(int(user_id))

# @app.route('/')
# def index():
#     return redirect(url_for('keycloak_login'))
# # @app.route('/')
# # def index():
# #     return render_template('login.html')

# ###;;okvc;avma;ovie;afa.

# @app.route('/admin_panel', methods=['GET', 'POST'])
# @login_required
# def admin_panel():
#     if current_user.role not in ['HR', 'Admin']:
#         abort(403)
#         flash("you cannot view this page", 'danger')
        
#     search_query = request.args.get('search', '').lower()

#     if request.method == 'POST':
#         name = request.form.get('name')
#         email = request.form.get('email')
#         role = request.form.get('role')
#         region = request.form.get('Region')
#         employee_id = request.form.get('employee_id')
#         skills=request.form.get('skills')
#         reporting_manager_ids = request.form.getlist('reporting_manager')
#         email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
#         if not re.match(email_pattern, email):
#             flash('Invalid email format.', 'danger')
#             return redirect(url_for('admin_panel'))
#         existing_user = Employee.query.filter(
#             (Employee.email == email) | (Employee.employee_id == employee_id)
#         ).first()
#         if existing_user:
#             flash('This email or Employee ID is already registered.', 'danger')
#             return redirect(url_for('admin_panel'))
#         reporting_managers = []
#         if reporting_manager_ids:
#             reporting_managers = Employee.query.filter(Employee.id.in_(reporting_manager_ids)).all()
#             for mgr in reporting_managers:
#                 if mgr.role not in ['Manager', 'R_Manager']:
#                     flash('Invalid reporting manager selected.', 'danger')
#                     return redirect(url_for('admin_panel'))
#         new_user = Employee(
#             name=name,
#             email=email,
#             role=role,
#             region=region,
#             employee_id=employee_id,
#             skills=skills,
#             reporting_managers=reporting_managers,
#             date_of_joining=datetime.now()
#         )
#         new_user.generate_reset_token()
#         try:
#             db.session.add(new_user)
#             db.session.commit()
#             hardcoded_base_url =  "http://aaram.adroitent.ai:8000/" 
#             reset_url = f"{hardcoded_base_url}{url_for('reset_password', token=new_user.password_reset_token)}"
#             app.logger.info(f"Generated Reset URL: {reset_url}")
#             try:
#                 send_email(
#                     to=new_user.email,
#                     subject="Set Your Password",
#                     template="emails/set_password.html",
#                     user=new_user,
#                     reset_url=reset_url
#                 )
#                 flash(f'Account created! A password setup email has been sent to {new_user.email}.', 'success')
#             except Exception as e:
#                 flash(f"Error sending password setup email: {e}", "danger")
#                 app.logger.info(f"Error sending password setup email: {e}", "danger")
#                 app.logger.error(f"Error sending email: {e}")
#         except Exception as e:
#             db.session.rollback()
#             flash(f'Error creating account: {e}', 'danger')
#             app.logger.info(f'Error creating account: {e}')
#     if search_query:
#         employees = Employee.query.filter(
#             (Employee.name.ilike(f'%{search_query}%')) |
#             (Employee.email.ilike(f'%{search_query}%')) |
#             (Employee.role.ilike(f'%{search_query}%'))
#         ).all()
#     else:
#         employees = Employee.query.all()
#     employees.sort(key=lambda x: x.name.lower())
#     roles = ['Manager', 'R_Manager']
#     managers = Employee.query.filter(Employee.role.in_(roles)).all()
#     messages = get_flashed_messages(with_categories=True)

#     return render_template('admin_panel.html', messages=messages, employees=employees, managers=managers, search_query=search_query)

# ###jflijseiflsevemlfjodvjdfl

# @app.route('/edit_employee/<int:employee_id>', methods=['GET', 'POST'], endpoint='edit_employee_page')
# @login_required
# def edit_employee(employee_id):
#     if current_user.role not in ['HR','Admin']:
#         abort(403)
#     employee = Employee.query.get(employee_id)
#     if not employee:
#         flash(f"No employee found with ID {employee_id}", "danger")
#         return redirect(url_for('admin_panel'))
    
#     if request.method == 'POST':
#         # Get the new employee ID from the form
#         new_employee_id = request.form.get('employee_id', employee.employee_id)
        
#         # Check for duplicate employee_id if it has changed
#         if new_employee_id != employee.employee_id:
#             with db.session.no_autoflush:
#                 existing_employee = Employee.query.filter_by(employee_id=new_employee_id).first()
#                 if existing_employee:
#                     flash('Employee ID already exists for another employee.', 'danger')
#                     return redirect(url_for('edit_employee_page', employee_id=employee.id))
        
#         # Update the employee details
#         employee.employee_id = new_employee_id
#         employee.name = request.form.get('name', employee.name)
#         employee.email = request.form.get('email', employee.email)
#         employee.role = request.form.get('role', employee.role)
#         employee.region = request.form.get('region', employee.region)
#         employee.skills = request.form.get('skills', employee.skills)
        
#         # Update reporting managers if provided
#         reporting_manager_ids = request.form.getlist('reporting_manager')
#         if reporting_manager_ids:
#             try:
#                 reporting_manager_ids = [int(rid) for rid in reporting_manager_ids if rid != '']
#             except Exception as e:
#                 flash('Invalid reporting manager selection.', 'danger')
#                 return redirect(url_for('edit_employee_page', employee_id=employee.id))
#             employee.reporting_managers = Employee.query.filter(Employee.id.in_(reporting_manager_ids)).all()
#         else:
#             employee.reporting_managers = []
        
#         try:
#             db.session.commit()
#             flash(f"Employee {employee.name} updated successfully!", "success")
#         except Exception as e:
#             db.session.rollback()
#             flash(f"Error updating employee: {e}", "danger")
#         return redirect(url_for('admin_panel'))
    
#     roles = ['Manager', 'R_Manager']
#     managers = Employee.query.filter(Employee.role.in_(roles)).all()
#     return render_template('edit_employee.html', employee=employee, managers=managers)


# @app.route('/delete_employee/<int:employee_id>', methods=['POST'], endpoint='delete_employee')
# @login_required
# def delete_employee(employee_id):
#     if current_user.role not in ['HR', 'Admin']:
#         abort(403)
#     employee = Employee.query.get(employee_id)
#     if not employee:
#         flash(f"No employee found with ID {employee_id}", "danger")
#         return redirect(url_for('admin_panel'))    
#     try:
#         employee.active = False  
#         db.session.commit()
#         flash(f"Employee {employee.name} deactivated successfully!", "success")
#     except Exception as e:
#         db.session.rollback()
#         flash(f"Error deactivating employee: {e}", "danger")
    
#     return redirect(url_for('admin_panel'))

# @app.route('/send_reset_password_email/<int:employee_id>', methods=['POST'])
# def send_reset_password_email(employee_id):
#     employee = Employee.query.get(employee_id)
#     if not employee:
#         flash("Employee not found.", "danger")
#         return redirect(url_for('admin_panel'))

#     employee.generate_reset_token()
#     try:
#         db.session.commit()
#     except Exception as e:
#         db.session.rollback()
#         flash(f"Error generating reset token: {e}", "danger")
#         return redirect(url_for('admin_panel'))
#     reset_link = url_for('reset_password', token=employee.password_reset_token, _external=True)

#     msg = Message(
#         subject="Password Reset Request",
#         recipients=[employee.email],
#         html=render_template('emails/password_reset.html', employee=employee, reset_link=reset_link)
#     )
#     try:
#         mail.send(msg)
#         flash(f"Password reset email sent to {employee.email}.", "success")
#     except Exception as e:
#         flash(f"Error sending email: {e}", "danger")

#     return redirect(url_for('admin_panel'))
# @app.route('/reset_password/<token>', methods=['GET', 'POST'])
# def reset_password(token):
#     employee = Employee.query.filter_by(password_reset_token=token).first()
#     if not employee:
#         flash("Invalid or expired reset token.", "danger")
#         return redirect(url_for('login'))
#     token_age = datetime.utcnow() - employee.token_created_at
#     if token_age.total_seconds() > 86400: 
#         flash("Reset token has expired. Please request a new one.", "danger")
#         return redirect(url_for('forgot_password'))

#     if request.method == 'POST':
#         new_password = request.form.get('new_password')
#         confirm_password = request.form.get('confirm_password')

#         if not new_password or not confirm_password:
#             flash('Both password fields are required.', 'danger')
#             return redirect(url_for('reset_password', token=token))

#         if new_password != confirm_password:
#             flash('Passwords do not match.', 'danger')
#             return redirect(url_for('reset_password', token=token))
#         employee.set_password(new_password) 
#         employee.password_reset_token = None
#         employee.token_created_at = None
#         try:
#             db.session.commit()
#             flash('Password reset successfully. Please login.', 'success')
#             return redirect(url_for('login'))
#         except Exception as e:
#             db.session.rollback()
#             flash(f"Error resetting password: {e}", "danger")

#     return render_template('reset_password.html', employee=employee)

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         email = request.form['email']
#         password = request.form['password']
#         user = Employee.query.filter_by(email=email).first()

#         if user and user.check_password(password):
#             login_user(user)
#             return redirect(url_for('dashboard'))
#         else:
#             flash('Login failed. Check your email or password.', 'login_danger')
#     messages = get_flashed_messages(with_categories=True)
#     return render_template('login.html', messages=messages)
# @app.route('/forgot_password', methods=['GET', 'POST'])
# def forgot_password():
#     if request.method == 'POST':
#         email = request.form.get('email')
#         employee = Employee.query.filter_by(email=email).first()

#         if not employee:
#             flash("No account found with that email address.", "forgot_danger")
#             return redirect(url_for('forgot_password'))
#         employee.generate_reset_token()
#         try:
#             db.session.commit()
#             reset_url = url_for('reset_password', token=employee.password_reset_token, _external=True)
            
#             app.logger.info(f"Generated reset URL: {reset_url}")
            
#             send_email(
#                 to=employee.email,
#                 subject="Reset Your Password",
#                 template="emails/reset_password.html",
#                 reset_url=reset_url
#             )
#             flash("A password reset link has been sent to your email address.", "forgot_success")
#             return redirect(url_for('login'))
#         except Exception as e:
#             db.session.rollback()
#             app.logger.error(f"Error sending reset email: {e}")
#             flash(f"Error sending reset email: {e}", "forgot_danger")
#     messages = get_flashed_messages(with_categories=True)
#     print("Debug messages:", messages)
#     return render_template('forgot_password.html', messages=messages)
# # Dashboards
# @app.route('/dashboard')
# @login_required
# def dashboard():
#     role = current_user.role.lower()
#     if role == 'manager':
#         return render_template('dashboard.html', user=current_user)
#     elif role == 'employee':
#         return render_template('dashboard.html', user=current_user)
#     elif role == 'hr':
#         return render_template('dashboard.html', user=current_user)
#     elif role == 'r_manager':
#         return render_template('dashboard.html', user=current_user)
#     else:
#         return render_template('admin_dashboard.html', user=current_user)
# # Route to logout
# # @app.route('/logout', methods=['POST'])
# # @login_required
# # def logout():
# #     logout_user()
# #     flash('You have been logged out.')
# #     return redirect(url_for('index'))

# # @app.route('/logout', methods=['GET', 'POST'])
# # @login_required
# # def logout():
# #     logout_user()

# #     keycloak_logout_url = (
# #         f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/logout"
# #         f"?client_id={KEYCLOAK_CLIENT_ID}"
# #         f"&post_logout_redirect_uri=http://127.0.0.1:8000/"
# #     )

# #     return redirect(keycloak_logout_url)




# @app.route('/logout', methods=['GET', 'POST'])
# @login_required
# def logout():
#     logout_user()

#     keycloak_logout_url = (
#         f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/logout"
#         f"?client_id={KEYCLOAK_CLIENT_ID}"
#         f"&post_logout_redirect_uri=http://13.127.222.213:8005/login"  # Changed this line
#     )

#     return redirect(keycloak_logout_url)

# @app.route('/apply_leave', methods=['GET', 'POST'])
# @login_required
# def apply_leave():
#     employee = current_user
#     client= None
#     assigned_clients = [assignment.client for assignment in employee.client_assignments]
#     if request.method == 'POST':
#         start_date = request.form.get('start_date')
#         end_date = request.form.get('end_date')
#         reason = request.form.get('reason')
#         leave_type = request.form.get('leave_type')
#         client = request.form.get('client') if len(assigned_clients)>1 else (assigned_clients[0].name if assigned_clients else None)
        
#         try:
#             MAX_REASON_LENGTH = 1000
#             if len(reason) > MAX_REASON_LENGTH:
#                 flash(f'Leave reason is too long. Please limit your explanation to {MAX_REASON_LENGTH} characters.', 'apply_leave_danger')
#                 return redirect(url_for('apply_leave'))
            
#             # Parse the dates
#             start_date_parsed = datetime.strptime(start_date, '%Y-%m-%d')
#             end_date_parsed = datetime.strptime(end_date, '%Y-%m-%d')
            
#             if start_date_parsed > end_date_parsed:
#                 flash('Start date cannot be after the end date.', 'apply_leave_danger')
#                 return redirect(url_for('apply_leave'))
            
#             current_date = start_date_parsed
#             while current_date <= end_date_parsed:
#                 if current_date.weekday() in [5, 6]:
#                     flash('Leave cannot be applied for Saturdays or Sundays.', 'apply_leave_warning')
#                     return redirect(url_for('apply_leave'))
#                 current_date += timedelta(days=1)
                
#             overlapping_leave = LeaveRequest.query.filter(
#                 LeaveRequest.employee_id == employee.id,
#                 LeaveRequest.start_date <= end_date_parsed,
#                 LeaveRequest.end_date >= start_date_parsed,
#                 LeaveRequest.status != 'cancelled'
#             ).first()
            
#             if overlapping_leave:
#                 flash('You already have a leave request overlapping with these dates.', 'apply_leave_warning')
#                 return redirect(url_for('apply_leave'))
            
#             leave_request = LeaveRequest(
#                 employee_id=employee.id,
#                 leave_type=leave_type,
#                 client=client,
#                 start_date=start_date_parsed,
#                 end_date=end_date_parsed,
#                 reason=reason
#             )
#             db.session.add(leave_request)
#             reporting_managers = employee.reporting_managers
#             if reporting_managers:
#                 try:
#                     for mgr in reporting_managers:
#                         send_email(
#                             to=mgr.email,
#                             subject='New Leave Request Submitted',
#                             template='emails/leave_request_notification.html',
#                             manager=mgr,
#                             employee=employee,
#                             leave_request=leave_request
#                         )
#                     db.session.commit()
#                     flash('Leave request submitted successfully and notification sent to your reporting managers.', 'apply_leave_success')
#                 except Exception as e:
#                     db.session.rollback()
#                     flash(f'Error sending notification emails: {e}', 'apply_leave_danger')
#             else:
#                 try:
#                     db.session.commit()
#                     flash('Leave request submitted, but no reporting manager found to notify.', 'apply_leave_warning')
#                 except SQLAlchemyError as e:
#                     db.session.rollback()
#                     flash(f'Error saving leave request: {e}', 'apply_leave_danger')
#         except Exception as e:
#             db.session.rollback()
#             flash(f'An unexpected error occurred: {e}', 'apply_leave_danger')
    
#     messages = get_flashed_messages(with_categories=True)
#     return render_template('apply_leave.html', employee=employee, messages=messages, user=current_user, client=client, assigned_clients=assigned_clients)
# @app.route('/view_leaves')
# @login_required
# def view_leaves():
#     if current_user.role in ['Manager', 'R_Manager']:
#         reporting_employees = (
#             db.session.query(Employee)
#             .join(employee_reporting_managers, Employee.id == employee_reporting_managers.c.employee_id)
#             .filter(employee_reporting_managers.c.manager_id == current_user.id)
#             .all()
#         )
#         reporting_employee_ids = [emp.id for emp in reporting_employees]
#         reporting_employee_ids.append(current_user.id)
#        # Sort by Pending/Approved/Rejected AND most recent leave at the top
#         leaves = LeaveRequest.query.filter(
#             LeaveRequest.employee_id.in_(reporting_employee_ids)
#         ).order_by(
#             case(
#                 (LeaveRequest.status == 'Pending', 1),
#                 (LeaveRequest.status == 'Approved', 2),
#                 (LeaveRequest.status == 'Rejected', 3),
#                 else_=4
#             ),
#             LeaveRequest.start_date.desc()  # Most recent first
#         ).all()
       
#         return render_template('view_leaves.html', leaves=leaves, user=current_user)
#     else:
#         # Sort employee's own leaves by most recent first
#         leaves = LeaveRequest.query.filter_by(employee_id=current_user.id)\
#                                    .order_by(LeaveRequest.start_date.desc()).all()
#         return render_template('view_employee_leaves.html', leaves=leaves, user=current_user)
 
 
# @app.route('/view_my_leaves')
# @login_required
# def view_my_leaves():
#     # Sort employee's leaves by most recent first
#     leaves = LeaveRequest.query.filter_by(employee_id=current_user.id)\
#                                .order_by(LeaveRequest.start_date.desc()).all()
#     return render_template('view_employee_leaves.html', leaves=leaves, user=current_user)
 
# @app.route('/approve_leave/<int:leave_id>', methods=['POST'])
# @login_required
# def approve_leave(leave_id):
#     if current_user.role not in ['Manager', 'R_Manager']:
#         flash('You do not have permission to approve leaves.', 'approve_leave_danger')
#         return redirect(url_for('index'))
#     leave_request = LeaveRequest.query.get(leave_id)
#     if not leave_request:
#         flash('Leave request not found.', 'approve_leave_danger')
#         return redirect(url_for('view_leaves'))
#     leave_request.status = 'Approved'
#     db.session.commit()
#     try:
#         send_email(
#             to=leave_request.employee.email,
#             subject='Leave Request Approved',
#             template='emails/leave_approval_notification.html',
#             leave_request=leave_request,
#             employee=leave_request.employee  
#         )
#         flash('Leave approved successfully, and notification sent!', 'approve_leave_success')
#     except Exception as e:
#         print(f"Error sending email: {e}")
#         flash('Leave approved, but email notification could not be sent.', 'approve_leave_warning')
#     return redirect(url_for('view_leaves'))
# @app.route('/reject_leave/<int:leave_id>', methods=['POST'])
# @login_required
# def reject_leave(leave_id):
#     if current_user.role not in ['Manager', 'R_Manager']:
#         flash('You do not have permission to reject leaves.', 'reject_leave_danger')
#         return redirect(url_for('view_leaves'))
#     leave_request = LeaveRequest.query.get(leave_id)
#     if not leave_request:
#         flash('Leave request not found.', 'danger')
#         return redirect(url_for('view_leaves'))
#     rejection_reason = request.form.get('rejection_reason')
#     if not rejection_reason:
#         flash('Rejection reason is required.', 'danger')
#         return redirect(url_for('view_leaves'))
#     leave_request.status = 'Rejected'
#     leave_request.rejection_reason = rejection_reason
#     db.session.commit()
#     try:
#         send_email(
#             to=leave_request.employee.email,
#             subject='Leave Request Rejected',
#             template='emails/leave_rejection_notification.html',
#             leave_request=leave_request,
#             employee=leave_request.employee,  
#             rejection_reason=rejection_reason
#         )
#         flash('Leave rejected successfully, and notification sent!', 'reject_leave_success')
#     except Exception as e:
#         print(f"Error sending email: {e}")
#         flash('Leave rejected, but email notification could not be sent.', 'reject_leave_warning')

#     return redirect(url_for('view_leaves'))  
# @app.route('/approved_leaves', methods=['GET'])
# @login_required
# def approved_leaves():
#     if current_user.role not in ['HR', 'R_Manager']:
#         flash('Only HR personnel can access this page.', 'danger')
#         return redirect(url_for('index'))
   
#     month = request.args.get('month', type=int)
#     year = request.args.get('year', type=int)
#     query = LeaveRequest.query.filter(LeaveRequest.status.in_(['Approved', 'Cancelled']))
   
#     if month is not None:
#         query = query.filter(extract('month', LeaveRequest.start_date) == month)
#     if year is not None:
#         query = query.filter(extract('year', LeaveRequest.start_date) == year)
   
#     approved_leaves = query.order_by(LeaveRequest.start_date.desc()).all()
   
#     for leave in approved_leaves:
#         normalized_leave_type = str(leave.leave_type).lower().strip()
       
#         if normalized_leave_type == 'half day':
#             leave.display_leave_type = 'Half Day Leave'
#         else:
#             leave.display_leave_type = 'Full Day Leave'
   
#     return render_template('approved_leaves.html', approved_leaves=approved_leaves, user=current_user)
# @app.route('/cancel_leave/<int:leave_id>', methods=['POST'])
# @login_required
# def cancel_leave(leave_id):
#     leave = LeaveRequest.query.get_or_404(leave_id)
    
#     if leave.employee_id != current_user.id and current_user.role not in ['Manager', 'R_Manager', 'HR']:
#         flash('You are not authorized to cancel this leave.', 'danger')
#         return redirect(url_for('view_leaves'))

#     if (current_user.role == 'Manager' and 
#         leave.status != 'Pending' and 
#         leave.employee_id != current_user.id):
#         flash('Managers can only cancel pending leaves.', 'warning')
#         return redirect(url_for('view_leaves'))
    
#     if leave.status not in ['Pending', 'Approved']:
#         flash('This leave cannot be cancelled.', 'warning')
#         return redirect(url_for('view_leaves'))
    
#     try:
#         is_employee_canceling = (leave.employee_id == current_user.id and current_user.role == 'Employee')
#         is_manager_canceling = (current_user.role in ['Manager', 'R_Manager'] and not is_employee_canceling)
        
#         if leave.status == 'Pending':
#             leave.status = 'Cancelled'
#             db.session.commit()
            
#             if is_manager_canceling:

#                 try:
                  
#                     send_email(
#                         to=leave.employee.email,
#                         subject='Your Pending Leave Has Been Cancelled',
#                         template='emails/employee_leave_cancellation_notification.html',
#                         employee=leave.employee,
#                         leave_request=leave,
#                         cancelled_by=current_user,
#                         now=datetime.now()
#                     )
#                     flash('Pending leave cancelled and employee notified.', 'success')
#                 except Exception as e:
#                     print(f"Failed to send email to employee: {str(e)}")
#                     flash('Leave cancelled but failed to notify employee.', 'warning')
#             else:
#                 flash('Pending leave has been cancelled.', 'success')
                
#         elif leave.status == 'Approved':
          
#             if current_user.role == 'Manager':
#                 flash('Managers cannot cancel approved leaves.', 'warning')
#                 return redirect(url_for('view_leaves'))
                
#             leave.status = 'Cancelled'
#             db.session.commit()
            
#             if is_employee_canceling:
              
#                 admin_recipients = []
            
#                 reporting_managers = leave.employee.reporting_managers
#                 admin_recipients.extend([(mgr.email, mgr) for mgr in reporting_managers])
                
#                 hr_personnel = current_user.query.filter_by(role='HR').all()
#                 admin_recipients.extend([(hr.email, hr) for hr in hr_personnel])
                
#                 unique_admin_recipients = {email: user for email, user in admin_recipients}
                
#                 admin_emails_sent = 0
#                 for email, recipient_user in unique_admin_recipients.items():
#                     try:
#                         send_email(
#                             to=email,
#                             subject=f'Leave Cancellation: {leave.employee.name}',
#                             template='emails/admin_leave_cancellation_notification.html',
#                             recipient=recipient_user,
#                             employee=leave.employee,
#                             leave_request=leave,
#                             cancelled_by=current_user,
#                             now=datetime.now()
#                         )
#                         admin_emails_sent += 1
#                     except Exception as e:
#                         print(f"Failed to send admin notification to {email}: {str(e)}")
#                 try:
#                     send_email(
#                         to=leave.employee.email,
#                         subject='Your Leave Has Been Cancelled',
#                         template='emails/employee_leave_cancellation_notification.html',
#                         employee=leave.employee,
#                         leave_request=leave,
#                         now=datetime.now()
#                     )
#                     employee_notified = True
#                 except Exception as e:
#                     print(f"Failed to send employee notification: {str(e)}")
#                     employee_notified = False
            
#                 messages = []
#                 if admin_emails_sent > 0:
#                     messages.append(f'Notifications sent to {admin_emails_sent} admin(s)')
#                 messages.append('Employee notified' if employee_notified else 'Failed to notify employee')
#                 flash('Leave cancelled. ' + ', '.join(messages) + '.', 'success' if admin_emails_sent > 0 or employee_notified else 'warning')
#             else:

#                 try:
#                     send_email(
#                         to=leave.employee.email,
#                         subject='Your Leave Has Been Cancelled',
#                         template='emails/employee_leave_cancellation_notification.html',
#                         employee=leave.employee,
#                         leave_request=leave,
#                         cancelled_by=current_user,
#                         now=datetime.now()
#                     )
#                     flash('Leave cancelled and employee notified.', 'success')
#                 except Exception as e:
#                     print(f"Failed to send email to employee: {str(e)}")
#                     flash('Leave cancelled but failed to notify employee.', 'warning')
    
#     except Exception as e:
#         print(f"Error cancelling leave: {str(e)}")
#         db.session.rollback()
#         flash('An error occurred while cancelling the leave.', 'danger')
    
#     return redirect(url_for('view_leaves'))
# @app.route('/employee_timesheets', methods=['GET'])
# @login_required
# def employee_timesheets():
#     if current_user.role not in ['Manager','Employee']:
#         abort(403)
#         flash('Only employees can access this page.', 'danger')
#         return redirect(url_for('index'))
#     timesheets = Timesheet.query.filter_by(employee_id=current_user.id).all()
#     from collections import defaultdict
#     timesheets_by_month = defaultdict(list)
#     current_month_rejected = False
#     for ts in timesheets:
#         month = ts.date.strftime('%B %Y')
#         timesheets_by_month[month].append(ts)
#         if (
#             month == datetime.now().strftime('%B %Y')
#             and ts.status == 'Rejected'
#         ):
#             current_month_rejected = True
#     current_month = datetime.now().strftime('%B %Y')
#     available_backfills = BackfillPermission.query.filter_by(
#         employee_id=current_user.id,
#         is_active=True
#     ).all()
 
#     has_current_month_timesheet = (
#         current_month in timesheets_by_month and
#         all(ts.status in ['Submitted', 'Pending'] for ts in timesheets_by_month[current_month])
#     )
#     messages=get_flashed_messages(with_categories=True)
   
#     return render_template(
#         'employee_timesheets.html',
#         timesheets_by_month=timesheets_by_month,
#         has_current_month_timesheet=has_current_month_timesheet,
#         current_month=current_month,
#         current_month_rejected=current_month_rejected,
#         datetime=datetime,
#         user=current_user,
#         available_backfills=available_backfills,
#         messages=messages
#     )
# ###########################################################################
    
# # Key Cloak
# KEYCLOAK_URL='http://3.108.139.110'
# KEYCLOAK_REALM='Adroitent'
# KEYCLOAK_CLIENT_ID='intraapps'
# KEYCLOAK_CLIENT_SECRET='7VtHOGsdixP4tBd0fXvFQwK7TLYmvq6U'
# KEYCLOAK_REDIRECT_URL='http://13.127.222.213:8005/auth/keycloak/callback'

# @app.route('/login/keycloak')
# def keycloak_login():
#     # redirect_uri = url_for('keycloak_callback', _external=True)
#     redirect_uri = "http://13.127.222.213:8005/auth/keycloak/callback"


#     auth_url = (
#         f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/auth"
#         f"?client_id={KEYCLOAK_CLIENT_ID}"
#         f"&response_type=code"
#         f"&scope=openid email profile"
#         f"&redirect_uri={redirect_uri}"
#     )

#     return redirect(auth_url)
# import requests
# # @app.route('/auth/keycloak/callback')
# # def keycloak_callback():
# #     code = request.args.get('code')
# #     if not code:
# #         abort(401)
# #  redirect_uri = "http://13.127.222.213:8005/auth/keycloak/callback" 
# #     # Exchange code for token
# #     token_resp = requests.post(
# #         f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/token",
# #         data={
# #             "grant_type": "authorization_code",
# #             "client_id": KEYCLOAK_CLIENT_ID,
# #             "client_secret": KEYCLOAK_CLIENT_SECRET,
# #             "code": code,
# #             "redirect_uri": redirect_uri 
# #         }
# #     )


# @app.route('/auth/keycloak/callback')
# def keycloak_callback():
#     code = request.args.get('code')
#     if not code:
#         abort(401)

#     redirect_uri = "http://13.127.222.213:8005/auth/keycloak/callback"

#     # Exchange code for token
#     token_resp = requests.post(
#         f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/token",
#         data={
#             "grant_type": "authorization_code",
#             "client_id": KEYCLOAK_CLIENT_ID,
#             "client_secret": KEYCLOAK_CLIENT_SECRET,
#             "code": code,
#             "redirect_uri": redirect_uri
#         }
#     )

#     token_data = token_resp.json()
#     access_token = token_data["access_token"]

    
#     # Get user info
#     userinfo = requests.get(
#         f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/userinfo",
#         headers={"Authorization": f"Bearer {access_token}"}
#     ).json()

#     email = userinfo.get("email")
#     keycloak_id = userinfo.get("sub")
#     name = userinfo.get("name")

#     # 🔑 Map to Employee table
#     user = Employee.query.filter_by(email=email).first()

#     if not user:
#         # First-time SSO user → create employee
#         user = Employee(
#             email=email,
#             name=name,
#             keycloak_id=keycloak_id,
#             auth_provider="keycloak",
#             role="employee",  # default
#             active=True
#         )
#         db.session.add(user)
#     else:
#         # Existing user → link Keycloak
#         user.keycloak_id = keycloak_id
#         user.auth_provider = "keycloak"

#     db.session.commit()

#     if not user.active:
#         abort(403)

#     login_user(user)
#     return redirect(url_for("dashboard"))

# #key Cloak

# @app.route('/fill_timesheet', methods=['GET', 'POST'])
# @app.route('/fill_timesheet/<int:backfill_month>/<int:backfill_year>', methods=['GET', 'POST'])
# @login_required
# def fill_timesheet(backfill_month=None, backfill_year=None):
#     if current_user.role not in ['Manager', 'Employee']:
#         abort(403)
#         flash('Only employees and managers can access this page.', 'danger')
#         return redirect(url_for('index'))

#     current_date = datetime.now()
#     is_backfill = bool(backfill_month and backfill_year)
    
#     if is_backfill:
#         permission = BackfillPermission.query.filter_by(
#             employee_id=current_user.id,
#             month=backfill_month,
#             year=backfill_year,
#             is_active=True
#         ).first()
        
#         if not permission:
#             flash('No permission to fill timesheet for this month.', 'danger')
#             return redirect(url_for('employee_timesheets'))
        
#         year, month = backfill_year, backfill_month
#         edit_allowed = True  # Always allow editing for backfill
#         current_month = datetime(year, month, 1).strftime('%B %Y')
#     else:
#         # Normal current month logic
#         year, month = current_date.year, current_date.month
#         current_month = current_date.strftime('%B %Y')
        
#         if current_date.day < 1:
#             flash("You can only fill timesheets after the 1st of the month.", 'fill_timesheet_warning')
#             return redirect(url_for('employee_timesheets'))
        
#         edit_allowed = current_date.day <= 30

#     start_date = datetime(year, month, 1)
#     end_date = (start_date.replace(day=28) + timedelta(days=4)).replace(day=1)
    
#     # Get assigned projects
#     assigned_projects = EmployeeProjectAssignment.query.filter_by(employee_id=current_user.id).all()
#     if not assigned_projects:
#         flash("No projects assigned. Please contact your manager.", 'fill_timesheet_warning')
#         return redirect(url_for('dashboard'))

#     # Build client → projects map
#     client_project_map = defaultdict(list)
#     for assignment in assigned_projects:
#         project = assignment.project
#         client = project.parent_client
#         if client and client.is_active and project.is_active:
#             client_project_map[client.name].append(project.name)

#     # Get existing timesheets
#     existing_timesheets = Timesheet.query.filter(
#         Timesheet.employee_id == current_user.id,
#         Timesheet.date >= start_date.date(),
#         Timesheet.date < end_date.date()
#     ).all()
#     ts_map = {(ts.date, ts.client, ts.project): ts for ts in existing_timesheets}

#     # Get leave info
#     leave_info_by_date_and_client = {}
#     approved_leaves = LeaveRequest.query.filter(
#         LeaveRequest.employee_id == current_user.id,
#         LeaveRequest.status == 'Approved',
#         LeaveRequest.start_date <= end_date.date(),
#         LeaveRequest.end_date >= start_date.date()
#     ).all()
#     for leave in approved_leaves:
#         for i in range((leave.end_date - leave.start_date).days + 1):
#             day = leave.start_date + timedelta(days=i)
#             if day.month == month and day.year == year:
#                 leave_info_by_date_and_client[(day, leave.client)] = {
#                     'hours': 4 if leave.leave_type == 'Half Day leave' else 0,
#                     'remark': 'Half Day Leave' if leave.leave_type == 'Half Day leave' else 'Leave',
#                     'editable_hours': False,
#                     'editable_remarks': leave.leave_type == 'Half Day leave'
#                 }

#     # Get holidays
#     holidays = Holiday.query.filter(
#         Holiday.date >= start_date.date(),
#         Holiday.date < end_date.date()
#     ).all()
#     holiday_dates = {h.date for h in holidays}

#     # Build timesheet data
#     timesheet_data = []
#     num_days = monthrange(year, month)[1]
#     for day in range(1, num_days + 1):
#         date_obj = datetime(year, month, day).date()
#         for client, projects in client_project_map.items():
#             for project in projects:
#                 key = (date_obj, client, project)
#                 ts = ts_map.get(key)

#                 hours = ''
#                 remark = ''
#                 read_only_hours = False
#                 read_only_remarks = False

#                 leave_data = leave_info_by_date_and_client.get((date_obj, client))
#                 if leave_data:
#                     hours = leave_data['hours']
#                     remark = leave_data['remark']
#                     read_only_hours = not leave_data['editable_hours']
#                     read_only_remarks = not leave_data['editable_remarks']
#                 elif date_obj in holiday_dates:
#                     hours = 0
#                     remark = 'Holiday'
#                 elif date_obj.weekday() >= 5:
#                     hours = 0
#                     remark = 'Saturday' if date_obj.weekday() == 5 else 'Sunday'
#                     read_only_hours = False
#                     read_only_remarks = False
#                 elif ts:
#                     hours = ts.hours_worked
#                     remark = ts.remarks
#                     read_only_hours = not ts.allow_editing
#                     read_only_remarks = not ts.allow_editing

#                 timesheet_data.append({
#                     'date': date_obj.strftime('%d-%m-%Y'),
#                     'client': client,
#                     'project': project,
#                     'hours_worked': hours,
#                     'remarks': remark,
#                     'read_only_hours': read_only_hours,
#                     'read_only_remarks': read_only_remarks
#                 })

#     # POST: Save submitted timesheets
#     if request.method == 'POST':
#         try:
#             dates = request.form.getlist('date')
#             clients = request.form.getlist('client')
#             projects = request.form.getlist('project')
#             hours_worked = request.form.getlist('hours_worked')
#             remarks = request.form.getlist('remarks')
#             action = request.form.get('action')

#             MAX_REMARK_LENGTH = 500
#             for remark in remarks:
#                 if len(remark) > MAX_REMARK_LENGTH:
#                     flash("Remarks must be less than 500 characters.", 'fill_timesheet_danger')
#                     return redirect(url_for('fill_timesheet', 
#                                           backfill_month=backfill_month, 
#                                           backfill_year=backfill_year) if is_backfill else url_for('fill_timesheet'))

#             for i in range(len(dates)):
#                 date_obj = datetime.strptime(dates[i], '%d-%m-%Y').date()
#                 client = clients[i]
#                 project = projects[i]
#                 remark = remarks[i].strip()
#                 try:
#                     hours = float(hours_worked[i]) if hours_worked[i].strip() else 0
#                 except:
#                     hours = 0

#                 ts = Timesheet.query.filter_by(
#                     employee_id=current_user.id,
#                     date=date_obj,
#                     client=client,
#                     project=project
#                 ).first()
#                 if ts:
#                     if ts.allow_editing or is_backfill:  # Allow editing for backfill
#                         ts.hours_worked = hours
#                         ts.remarks = remark
#                         ts.status = 'Draft' if action == 'save_draft' else 'Pending'
#                         ts.allow_editing = (action == 'save_draft')
#                         ts.is_draft = (action == 'save_draft')
#                 else:
#                     new_ts = Timesheet(
#                         employee_id=current_user.id,
#                         date=date_obj,
#                         client=client,
#                         project=project,
#                         hours_worked=hours,
#                         remarks=remark,
#                         status='Draft' if action == 'save_draft' else 'Pending',
#                         allow_editing=(action == 'save_draft'),
#                         is_draft=(action == 'save_draft')
#                     )
#                     db.session.add(new_ts)

#             # If this is a backfill submission, deactivate the permission after successful submission
#             if is_backfill and action == 'submit':
#                 permission = BackfillPermission.query.filter_by(
#                     employee_id=current_user.id,
#                     month=month,
#                     year=year,
#                     is_active=True
#                 ).first()
#                 if permission:
#                     permission.is_active = False

#             db.session.commit()
            
#             flash_msg = f"Timesheet {'draft saved' if action == 'save_draft' else 'submitted'} for {current_month}."
#             flash_category = 'fill_timesheet_success' if action == 'submit' else 'fill_timesheet_info'
            
#             # Add backfill indication to flash message
#             if is_backfill and action == 'submit':
#                 flash_msg += " (Backfill submission completed)"
            
#             flash(flash_msg, flash_category)
#             return redirect(url_for('employee_timesheets'))

#         except Exception as e:
#             db.session.rollback()
#             print(f"[Timesheet Save Error] {e}")
#             flash(f"An error occurred while saving your timesheet: {e}", 'fill_timesheet_danger')

#     return render_template(
#         'fill_timesheet.html',
#         current_month=current_month,
#         timesheet_data=timesheet_data,
#         client_project_map=client_project_map,
#         edit_allowed=edit_allowed,
#         is_backfill=is_backfill,
#         user=current_user
#     )
# ###############################################  
  
# @app.route('/view_timesheet/<string:month>', methods=['GET'])
# @login_required
# def view_timesheet(month):
#     if current_user.role not in ['Employee', 'Manager']:
#         abort(403)
#         flash('Only employees can access this page.', 'danger')
#         return redirect(url_for('index'))

#     try:
#         month_date = datetime.strptime(month, '%B %Y')
#     except ValueError:
#         flash("Invalid month format.", 'danger')
#         return redirect(url_for('employee_timesheets'))

#     start_date = month_date.replace(day=1)
#     end_date = (start_date + timedelta(days=32)).replace(day=1) - timedelta(days=1)

#     timesheets = Timesheet.query.filter(
#         Timesheet.employee_id == current_user.id,
#         Timesheet.date >= start_date.date(),
#         Timesheet.date <= end_date.date()
#     ).order_by(Timesheet.date).all()

#     all_timesheets = []
#     clients = set()
#     projects_by_client = {}

#     for ts in timesheets:
#         client = (ts.client or "N/A").strip()
#         project = (ts.project or "N/A").strip()
#         clients.add(client)

#         if client not in projects_by_client:
#             projects_by_client[client] = set()
#         projects_by_client[client].add(project)

#         all_timesheets.append({
#             'date': ts.date.strftime('%d-%m-%Y'),
#             'client': client,
#             'project': project,
#             'hours_worked': ts.hours_worked or 0.0,
#             'remarks': ts.remarks or ""
#         })

#     sorted_clients = sorted(clients)
#     selected_client = sorted_clients[0] if sorted_clients else None

#     return render_template(
#         'view_timesheet.html',
#         month=month,
#         timesheets=all_timesheets,
#         clients=sorted_clients,
#         projects_by_client={k: sorted(v) for k, v in projects_by_client.items()},
#         selected_client=selected_client,
#         user=current_user
#     )
# @app.route('/manager_timesheets', methods=['GET'])
# @login_required
# def manager_timesheets():
#     if current_user.role not in ['Manager', 'HR', 'R_Manager']:
#         abort(403)
#         flash('Only managers and HR can access this page.', 'danger')
#         return redirect(url_for('index'))    
#     search_query = request.args.get('search', '').strip().lower()    
#     if current_user.role == 'Manager':
#         employee_query = Employee.query.filter(
#             Employee.reporting_managers.any(Employee.id == current_user.id)
#         )
#     elif current_user.role in ['HR', 'R_Manager']:
#         employee_query = Employee.query
#     if search_query:
#         employee_query = employee_query.filter(
#             Employee.name.ilike(f"%{search_query}%")
#         )    
#     page = request.args.get('page', 1, type=int)
#     per_page = 5
#     pagination = employee_query.paginate(page=page, per_page=per_page, error_out=False)
#     employees = pagination.items
#     return render_template(
#         'manager_timesheets.html',
#         employees=employees,
#         pagination=pagination,
#         current_user=current_user,
#         user= current_user,
#         search_query=search_query
#     )
    
# @app.route('/view_employee_timesheets/<int:employee_id>', methods=['GET'])
# @login_required
# def view_employee_timesheets(employee_id):
#     if current_user.role not in ['Manager', 'HR', 'R_Manager']:
#         abort(403)
#         flash('Access restricted to Managers and HR.', 'danger')
#         return redirect(url_for('index'))
 
#     employee = Employee.query.get(employee_id)
#     if not employee:
#         flash('Employee not found.', 'danger')
#         return redirect(url_for('manager_timesheets'))
 
#     if current_user.role == 'Manager' and current_user not in employee.reporting_managers:
#         flash('Access restricted to the reporting manager of this employee.', 'danger')
#         return redirect(url_for('manager_timesheets'))
 
#     timesheets = Timesheet.query.filter_by(employee_id=employee_id, is_draft=False).order_by(Timesheet.date).all()
#     current_clients = {
#         assn.client.name.strip()
#         for assn in EmployeeClientAssignment.query
#                      .filter_by(employee_id=employee_id)
#                      .join(Client)
#                      .filter(Client.is_active == True)
#                      .all()
#     }
 
#     current_projects = {
#         assn.project.name.strip()
#         for assn in EmployeeProjectAssignment.query
#                      .filter_by(employee_id=employee_id)
#                      .join(Project)
#                      .filter(Project.is_active == True)
#                      .all()
#     }
 
#     show_client_filter = len(current_clients) > 1
#     show_project_filter = len(current_projects) > 1
#     leave_requests = LeaveRequest.query.filter_by(employee_id=employee_id, status='Approved').order_by(LeaveRequest.start_date).all()
 
#     timesheets_by_month = defaultdict(list)
#     leaves_by_month = defaultdict(list)
#     monthly_leave_summary = defaultdict(int)
#     total_hours_by_month = defaultdict(int)
 
#     missing_months_with_resubmit = []
   
#     if current_user.role == 'HR':
#         current_date = datetime.now()
       
#         for i in range(1, 7):
#             check_month = current_date - relativedelta(months=i)
#             month_str = check_month.strftime('%B %Y')
#             month_start = check_month.replace(day=1)
#             month_end = (month_start + relativedelta(months=1)) - timedelta(days=1)
           
#             month_timesheets = Timesheet.query.filter(
#                 Timesheet.employee_id == employee_id,
#                 Timesheet.date >= month_start,
#                 Timesheet.date <= month_end,
#                 Timesheet.is_draft == False
#             ).count()
           
#             if month_timesheets == 0:
#                 missing_months_with_resubmit.append({
#                     'month_str': month_str,
#                     'year': check_month.year,
#                     'month_num': check_month.month
#                 })
 
#     leave_info = {}
#     for lr in leave_requests:
#         month_str = lr.start_date.strftime('%B %Y')
#         for i in range((lr.end_date - lr.start_date).days + 1):
#             day = lr.start_date + timedelta(days=i)
#             leave_info[(day, lr.client)] = lr.leave_type
 
#             leaves_by_month[month_str].append({
#                 'date': day.strftime('%d-%m-%Y'),
#                 'leave_type': lr.leave_type,
#                 'client': lr.client if lr.client else 'N/A'
#             })
#             monthly_leave_summary[month_str] += 1
 
#     for ts in timesheets:
#         month_str = ts.date.strftime('%B %Y')
#         date_obj = ts.date
#         client = ts.client if ts.client else 'N/A'
 
#         leave_key = (date_obj, client)
#         if leave_key in leave_info:
#             leave_type = leave_info[leave_key]
#             if leave_type == 'Half Day leave':
#                 hours_worked = 4
#                 remarks = 'Half Day Leave'
#             else:
#                 hours_worked = 0
#                 remarks = 'Leave'
#         else:
#             hours_worked = ts.hours_worked if ts.hours_worked is not None else 0
#             remarks = ts.remarks if ts.remarks else ''
 
#         timesheets_by_month[month_str].append({
#             'formatted_date': date_obj.strftime('%d-%m-%Y'),
#             'employee_id': employee.employee_id,
#             'employee_name': employee.name,
#             'client': client,
#             'project': ts.project if ts.project else 'N/A',
#             'hours_worked': hours_worked,
#             'remarks': remarks
#         })
#         total_hours_by_month[month_str] += hours_worked
 
#     sorted_months = sorted(timesheets_by_month.keys(), key=lambda m: datetime.strptime(m, '%B %Y'), reverse=True)
#     timesheet_data = timesheets_by_month
 
#     finalized_hours_by_month = {
#         (f.year, f.month): f.finalized_hours
#         for f in FinalizedMonthlyHours.query.filter_by(employee_id=employee.id).all()
#     }
 
#     approved_hours_by_month = {
#         month: finalized_hours_by_month.get((
#             datetime.strptime(month, '%B %Y').year,
#             datetime.strptime(month, '%B %Y').month
#         ), None)
#         for month in sorted_months
#     }
 
#     return render_template(
#         'view_employee_timesheets.html',
#         employee=employee,
#         timesheets_by_month=timesheets_by_month,
#         total_hours_by_month=total_hours_by_month,
#         approved_hours_by_month=approved_hours_by_month,
#         sorted_months=sorted_months,
#         leaves_by_month=leaves_by_month,
#         user=current_user,
#         monthly_leave_summary=monthly_leave_summary,
#         timesheet_data=timesheet_data,
#         show_client_filter=show_client_filter,
#         show_project_filter=show_project_filter,
#         current_clients=sorted(current_clients),
#         current_projects=sorted(current_projects),
#         missing_months_with_resubmit=missing_months_with_resubmit
#     )
# @app.route('/enable_resubmission', methods=['POST'])
# @login_required
# def enable_resubmission():
#     if current_user.role != 'HR':
#         abort(403)
#         flash('Only HR can enable resubmission.', 'danger')
#         return redirect(url_for('index'))
    
#     employee_id = request.form.get('employee_id')
#     month = int(request.form.get('month'))
#     year = int(request.form.get('year'))
    
#     # Create backfill permission
#     permission = BackfillPermission(
#         employee_id=employee_id,
#         month=month,
#         year=year,
#         enabled_by=current_user.id,
#         enabled_at=datetime.now(),
#         is_active=True
#     )
#     db.session.add(permission)
#     db.session.commit()
    
#     employee = Employee.query.get(employee_id)
#     month_str = datetime(year, month, 1).strftime('%B %Y')
    
#     flash(f'Resubmission enabled for {employee.name} for {month_str}', 'success')
#     return redirect(url_for('view_employee_timesheets', employee_id=employee_id))


# #################################
# @app.route('/approved_hours/<int:employee_id>', methods=['GET'])
# @login_required
# def view_details(employee_id):
#     employee = Employee.query.get(employee_id)
#     if not employee:
#         flash('Employee not found.', 'danger')
#         return redirect(url_for('approved_hours_list'))
 
#     # Optional: capture the 'month' query parameter if needed:
#     month_str = request.args.get('month')
 
#     ts_entries = Timesheet.query.filter(
#         Timesheet.employee_id == employee_id,
#         Timesheet.is_draft == False,
#         Timesheet.status == 'Approved'
#     ).order_by(Timesheet.date).all()
 
#     leave_requests = LeaveRequest.query.filter_by(
#         employee_id=employee_id,
#         status='Approved'
#     ).order_by(LeaveRequest.start_date).all()
 
#     timesheets_by_month = defaultdict(list)
#     total_hours_by_month = defaultdict(float)
#     leaves_by_month = defaultdict(list)
 
#     # Process leave requests per day
#     for lr in leave_requests:
#         month_label = lr.start_date.strftime('%B %Y')
#         for i in range((lr.end_date - lr.start_date).days + 1):
#             day = lr.start_date + timedelta(days=i)
#             leaves_by_month[month_label].append({
#                 'date': day.strftime('%d-%m-%Y'),
#                 'leave_type': lr.leave_type,
#                 'client': lr.client or 'N/A'
#             })
 
#     # Process timesheet entries per month
#     for ts in ts_entries:
#         month_label = ts.date.strftime('%B %Y')
#         timesheets_by_month[month_label].append({
#             'formatted_date': ts.date.strftime('%d-%m-%Y'),
#             'employee_id': employee.employee_id,
#             'employee_name': employee.name,
#             'client': ts.client or 'N/A',
#             'project': ts.project or 'N/A',
#             'hours_worked': ts.hours_worked or 0,
#             'remarks': ts.remarks or ''
#         })
#         total_hours_by_month[month_label] += ts.hours_worked or 0
 
#     sorted_months = sorted(
#         timesheets_by_month.keys(),
#         key=lambda m: datetime.strptime(m, '%B %Y'),
#         reverse=True
#     )
 
#     return render_template(
#         'view_details.html',
#         employee=employee,
#         user=current_user,
#         timesheets_by_month=timesheets_by_month,
#         total_hours_by_month=total_hours_by_month,
#         leaves_by_month=leaves_by_month,
#         sorted_months=sorted_months
#     )
    
    
# ########################################################################
# @app.route('/download_timesheet/<int:employee_id>/<month>', methods=['GET'])
# @login_required
# def download_timesheet(employee_id, month):
#     import calendar
#     if current_user.role not in ['Manager', 'HR', 'R_Manager']:
#         abort(403)
#         flash('Access restricted to Managers and HR.', 'danger')
#         return redirect(url_for('index'))
#     employee = Employee.query.get(employee_id)
#     if not employee:
#         flash('Employee not found.', 'danger')
#         return redirect(url_for('manager_timesheets'))
#     try:
#         dt = datetime.strptime(month, "%B %Y")
#     except ValueError:
#         flash('Invalid month format.', 'danger')
#         return redirect(url_for('manager_timesheets'))
#     year, month_num = dt.year, dt.month
#     last_day = calendar.monthrange(year, month_num)[1]
#     timesheets = Timesheet.query.filter(
#         Timesheet.employee_id == employee_id,
#         Timesheet.date >= datetime(year, month_num, 1),
#         Timesheet.date <= datetime(year, month_num, last_day),
#         Timesheet.is_draft == False
#     ).order_by(Timesheet.date.asc()).all()
#     timesheet_data = []
#     for ts in timesheets:
#         timesheet_data.append({
#             'Date': ts.date.strftime('%d-%m-%Y'),
#             'Employee ID': employee.employee_id,
#             'Employee Name': employee.name,
#             'Client': ts.client or '',
#             'Project': ts.project or '',
#             'Hours Worked': int(ts.hours_worked) if ts.hours_worked else 0,
#             'Remarks': ts.remarks or '',
#         })
#     df = pd.DataFrame(timesheet_data)
#     filename = f'timesheet_{employee.employee_id}_{month.replace(" ", "_")}.xlsx'
#     df.to_excel(filename, index=False)
#     return send_file(filename, as_attachment=True)
# @app.route('/approve_timesheets/<int:employee_id>/<string:month>', methods=['POST'])
# @login_required
# def approve_timesheets(employee_id, month):
#     if current_user.role not in ['Manager', 'HR', 'R_Manager']:
#         abort(403)
#         flash('Access restricted to Managers and HR.', 'approve_timesheets_danger')
#         return redirect(url_for('dashboard'))
#     try:
#         month_date = datetime.strptime(month, '%B %Y')
#     except ValueError:
#         flash("Invalid month format. Use 'Month Year' format (e.g., 'December 2024').", 'approve_timesheets_danger')
#         return redirect(url_for('pending_timesheets'))
    
#     timesheets = Timesheet.query.filter(
#         Timesheet.employee_id == employee_id,
#         Timesheet.status == 'Pending',
#         Timesheet.date.between(
#             month_date.replace(day=1),
#             (month_date.replace(day=1) + timedelta(days=32)).replace(day=1) - timedelta(days=1)
#         )
#     ).all()

#     if not timesheets:
#         flash('No pending timesheets found for the selected employee and month.', 'approve_timesheets_danger')
#         return redirect(url_for('pending_timesheets'))
    
#     for timesheet in timesheets:
#         timesheet.status = 'Approved'
#         timesheet.manager_remarks = request.form.get('manager_remarks', '')

#     try:
#         db.session.commit()
#         flash(f'Timesheets for {month} approved successfully.', 'approve_timesheets_success')
#         # Send email notification using the existing template
#         employee = Employee.query.get(employee_id)
#         if employee and employee.email:
#             subject = f"Timesheet Approved for {month}"
#             context = {
#                 'employee': employee,
#                 'month': month,
#                 'timesheets': timesheets,
#                 'timesheet': timesheets[0] if timesheets else None
#             }
#             try:
#                 send_email(
#                     to=employee.email,
#                     subject=subject,
#                     template='emails/timesheet_approval_notification.html',
#                     **context
#                 )
#                 print(f"Attempted to send approval email to {employee.email} with subject: '{subject}'")
#             except Exception as email_error:
#                 print(f"Error sending approval email: {email_error}")
#     except Exception as e:
#         print(e)
#         db.session.rollback()
#         flash(f'Error approving timesheets: {e}', 'approve_timesheets_danger')
    
#     return redirect(url_for('pending_timesheets'))
# @app.route('/reject_timesheets/<int:employee_id>/<string:month>', methods=['POST'])
# @login_required
# def reject_timesheets(employee_id, month):
#     if current_user.role not in ['Manager', 'HR', 'R_Manager']:
#         abort(403)
#         flash('Only managers can perform this action.', 'reject_timesheets_danger')
#         return redirect(url_for('pending_timesheets'))
#     try:
#         month_date = datetime.strptime(month, '%B %Y')
#         start_date = month_date.replace(day=1)
#         end_date = (start_date + timedelta(days=32)).replace(day=1) - timedelta(days=1)
#         timesheets = Timesheet.query.filter(
#             Timesheet.employee_id == employee_id,
#             Timesheet.date >= start_date,
#             Timesheet.date <= end_date,
#             Timesheet.status == 'Pending'
#         ).all()
#         if not timesheets:
#             flash('No pending timesheets found for the selected month.', 'reject_timesheets_danger')
#             return redirect(url_for('pending_timesheets'))
        
#         manager_remarks = request.form.get('manager_remarks', '').strip()
#         if not manager_remarks:
#             flash('Please provide a reason for rejecting the timesheets.', 'reject_timesheets_danger')
#             return redirect(url_for('pending_timesheets'))
        
#         for timesheet in timesheets:
#             timesheet.status = 'Rejected'
#             timesheet.manager_remarks = manager_remarks
#             timesheet.allow_editing = True
        
#         db.session.commit()
#         flash(f"Timesheets for {month} rejected successfully with reason: {manager_remarks}.", 'reject_timesheets_success')

#         employee = Employee.query.get(employee_id)
#         if employee and employee.email:
#             subject = f"Timesheet Rejected for {month}"
#             context = {
#                 'employee': employee,
#                 'month': month,
#                 'manager_remarks': manager_remarks,
#                 'timesheets': timesheets,
#                 'timesheet': timesheets[0] if timesheets else None
#             }            
#             try:
#                 send_email(
#                     to=employee.email,
#                     subject=subject,
#                     template='emails/timesheet_rejection.html',
#                     **context
#                 )
#                 print(f"Attempted to send rejection email to {employee.email} with subject: '{subject}'")
#             except Exception as email_error:
#                 print(f"Error sending rejection email: {email_error}")
#         else:
#             print("Employee record not found or missing email address.")
#     except Exception as e:
#         print(f"Error in reject_timesheets endpoint: {e}")
#         db.session.rollback()
#         flash(f"Error rejecting timesheets: {e}", 'reject_timesheets_danger')

#     return redirect(url_for('pending_timesheets'))
# @app.route('/pending_timesheets', methods=['GET'])
# @login_required
# def pending_timesheets():
#     if current_user.role not in ['Manager', 'HR', 'R_Manager']:
#         abort(403)
#         flash('Access restricted to Managers and HR.', 'pending_ts_danger')
#         return redirect(url_for('dashboard'))

#     if current_user.role == 'Manager':
#         all_employees = Employee.query.filter(
#             Employee.reporting_managers.any(Employee.id == current_user.id),
#             Employee.active == True
#         ).all()
#     else:
#         all_employees = Employee.query.filter(
#             Employee.active == True
#         )

#     if not all_employees:
#         flash('No employees found in the system.', 'pending_ts_warning')
#         return render_template('pending_timesheets.html', employees_needing_timesheets=[], employees_with_submissions=[])

#     all_employee_ids = [e.id for e in all_employees]
#     IST = pytz.timezone('Asia/Kolkata')
#     current_date = datetime.now(IST)
#     start_current = datetime(current_date.year, current_date.month, 1)
#     end_current = (start_current.replace(day=28) + timedelta(days=4)).replace(day=1)
#     flag_path = FLAG_DIR / f"auto_approved_{current_date:%Y_%m}.flag"
#     if flag_path.exists() and not session.get("auto_notice_seen"):
#         flash("All pending non-draft timesheets for this month were auto-approved on the 5th.", "info")
#         session["auto_notice_seen"] = True

#     # flag_path = f"/tmp/auto_approved_{current_date.strftime('%Y_%m')}.flag"
#     # pending_ts=[]
#     # if current_date.day == 5 and not os.path.exists(flag_path):
#     #     print(f"[AUTO-APPROVAL] Running for {current_date.strftime('%B %Y')}")
#     #     pending_ts = Timesheet.query.filter(
#     #         Timesheet.employee_id.in_(all_employee_ids),
#     #         Timesheet.date >= start_current,
#     #         Timesheet.date < end_current,
#     #         Timesheet.status == 'Pending',
#     #         Timesheet.is_draft == False,
#     #         Timesheet.remarks != 'Leave'
#     #     ).all()

#     # for ts in pending_ts:
#     #     ts.status = 'Approved'
#     # try:
#     #     db.session.commit()
#     #     with open(flag_path, 'w') as f:
#     #         f.write('done')
#     #     flash("All pending (non-draft) working timesheets for the current month have been automatically approved.", "pending_ts_success")
#     # except Exception as e:
#     #     db.session.rollback()
#     #     flash(f"Error during auto-approval: {e}", "pending_ts_danger")

#     holidays = Holiday.query.filter(
#         Holiday.date >= start_current.date(),
#         Holiday.date < end_current.date()
#     ).all()
#     holiday_dates = {h.date for h in holidays}

#     all_leaves = LeaveRequest.query.filter(
#         LeaveRequest.employee_id.in_(all_employee_ids),
#         LeaveRequest.status == 'Approved',
#         LeaveRequest.start_date <= end_current.date(),
#         LeaveRequest.end_date >= start_current.date()
#     ).all()

#     leave_dates_by_employee = defaultdict(set)
#     for leave in all_leaves:
#         days = (leave.end_date - leave.start_date).days + 1
#         for i in range(days):
#             day = leave.start_date + timedelta(days=i)
#             if start_current.date() <= day < end_current.date():
#                 leave_dates_by_employee[leave.employee_id].add(day)

#     employees_with_submissions = []
#     employees_needing_timesheets = []
#     num_days = monthrange(current_date.year, current_date.month)[1]

#     for employee in all_employees:
#         submitted_days = Timesheet.query.filter(
#             Timesheet.employee_id == employee.id,
#             Timesheet.date >= start_current,
#             Timesheet.date < end_current,
#             Timesheet.is_draft == False
#         ).with_entities(Timesheet.date).all()
#         submitted_dates = {ts.date for ts in submitted_days}

#         required_dates = set()
#         for day in range(1, num_days + 1):
#             date_obj = datetime(current_date.year, current_date.month, day).date()

#             if date_obj.weekday() >= 5:
#                 continue

#             if date_obj in holiday_dates:
#                 continue

#             if date_obj in leave_dates_by_employee.get(employee.id, set()):
#                 continue

#             required_dates.add(date_obj)

#         if required_dates.issubset(submitted_dates):
#             last_ts = Timesheet.query.filter(
#                 Timesheet.employee_id == employee.id,
#                 Timesheet.date >= start_current,
#                 Timesheet.date < end_current,
#                 Timesheet.is_draft == False,
#                 Timesheet.remarks != 'Leave'
#             ).order_by(Timesheet.last_modified.desc()).first()

#             employees_with_submissions.append({
#                 'employee': employee,
#                 'last_submission_date': last_ts.last_modified if last_ts else None,
#                 'statuses': {last_ts.status} if last_ts else set(),
#                 'manager_remarks': last_ts.manager_remarks if last_ts and last_ts.status == 'Rejected' else None
#             })
#             employees_with_submissions.sort(key=lambda x: x['last_submission_date'] or datetime.min, reverse=True)
#         else:
#             employees_needing_timesheets.append(employee)

#     messages = get_flashed_messages(with_categories=True)

#     return render_template(
#         'pending_timesheets.html',
#         employees_needing_timesheets=employees_needing_timesheets,
#         employees_with_submissions=employees_with_submissions,
#         user=current_user,
#         messages=messages
#     )
# @app.route('/toggle_timesheet_editing/<int:employee_id>/<string:month>', methods=['POST'])
# @login_required
# def toggle_timesheet_editing(employee_id, month):
#     if current_user.role not in ['Manager', 'HR']:
#         flash('Only managers can perform this action.', 'danger')
#         return redirect(url_for('dashboard'))
#     try:
#         month_date = datetime.strptime(month, '%B %Y')
#         start_date = month_date.replace(day=1)
#         end_date = (start_date + timedelta(days=32)).replace(day=1) - timedelta(days=1)
#         timesheets = Timesheet.query.filter(
#             Timesheet.employee_id == employee_id,
#             Timesheet.date.between(start_date, end_date)
#         ).all()
#         if not timesheets:
#             flash('No timesheets found for the selected month.', 'warning')
#             return redirect(url_for('manager_timesheets'))
#         for timesheet in timesheets:
#             timesheet.allow_editing = not timesheet.allow_editing
#         db.session.commit()
#         status = 'enabled' if timesheets[0].allow_editing else 'disabled'
#         flash(f'Timesheet editing has been {status} for {month}.', 'success')
#     except Exception as e:
#         db.session.rollback()
#         flash(f'Error toggling editing: {e}', 'danger')
#     return redirect(url_for('view_employee_timesheets', employee_id=employee_id))
# def fetch_dropdown_data():
#     employees = Employee.query.filter_by(role='employee').all()
#     clients = Client.query.filter_by(is_active=True).all()
#     projects = Project.query.filter_by(is_active=True).join(Client).all()
#     return employees, clients, projects

# @app.route('/update_project_name', methods=['POST'])
# @login_required
# def update_project_name():
#     if current_user.role not in ['Manager', 'HR']:
#         abort(403)

#     project_id = request.form.get('project_id')
#     new_name = request.form.get('project_name', '').strip()

#     if not new_name:
#         flash('Project name cannot be empty.', 'danger')
#         return redirect(url_for('manage_assignments'))

#     project = Project.query.get(project_id)
#     if not project:
#         flash('Project not found.', 'danger')
#         return redirect(url_for('manage_assignments'))

#     project.name = new_name
#     db.session.commit()
#     flash('Project name updated successfully.', 'success')
#     return redirect(url_for('manage_assignments'))

# @app.route('/update_client_name', methods=['POST'])
# @login_required
# def update_client_name():
#     if current_user.role not in ['Manager', 'HR']:
#         abort(403)

#     client_id = request.form.get('client_id')
#     newclient_name = request.form.get('client_name', '').strip()

#     if not newclient_name:
#         flash('Project name cannot be empty.', 'danger')
#         return redirect(url_for('manage_assignments'))

#     client = Client.query.get(client_id)
#     if not client:
#         flash('Client not found.', 'danger')
#         return redirect(url_for('manage_assignments'))

#     client.name = newclient_name
#     db.session.commit()
#     flash('Client name updated successfully.', 'success')
#     return redirect(url_for('manage_assignments'))


# @app.route('/manage_assignments', methods=['GET', 'POST'])
# @login_required
# def manage_assignments():
#     """Manage Assignments: Assign clients/projects to employees or managers."""
#     if current_user.role not in ['Manager', 'HR']:
#         abort(403)
#         flash('Access restricted to managers and HR.', 'danger')
#         return redirect(url_for('index'))
    
#     if request.method == 'POST':
#         action = request.form.get('action')
#         user_id = request.form.get('user_id')
        
#         if not user_id:
#             flash('Please select an employee/manager.', 'error')
#             return redirect(url_for('manage_assignments'))
            
#         user = Employee.query.get(user_id)
#         if not user:
#             flash('Selected user not found.', 'error')
#             return redirect(url_for('manage_assignments'))
        
#         if action == 'assign_client':
#             client_ids = request.form.getlist('client_ids[]')
#             if not client_ids:
#                 flash('Please select at least one client.', 'error')
#             else:
#                 assigned_count = 0
#                 for client_id in client_ids:
#                     client = Client.query.get(client_id)
#                     if client and client.is_active:  # Only assign active clients
#                         existing_assignment = EmployeeClientAssignment.query.filter_by(
#                             employee_id=user.id, client_id=client.id
#                         ).first()
#                         if not existing_assignment:
#                             assignment = EmployeeClientAssignment(employee_id=user.id, client_id=client.id)
#                             db.session.add(assignment)
#                             assigned_count += 1
#                 db.session.commit()
#                 if assigned_count > 0:
#                     flash(f"Assigned {user.name} to {assigned_count} client(s) successfully.", 'success')
#                 else:
#                     flash("No new clients were assigned (they may already be assigned or inactive).", 'info')
        
#         elif action == 'delete_client':
#             client_ids = request.form.getlist('client_ids[]')
#             if not client_ids:
#                 flash('Please select at least one client to remove.', 'error')
#             else:
#                 deleted_count = 0
#                 for client_id in client_ids:
#                     assignment = EmployeeClientAssignment.query.filter_by(
#                         employee_id=user.id, client_id=client_id
#                     ).first()
#                     if assignment:
#                         db.session.delete(assignment)
#                         deleted_count += 1
#                 db.session.commit()
#                 if deleted_count > 0:
#                     flash(f"Removed {deleted_count} client(s) from {user.name} successfully.", 'success')
#                 else:
#                     flash("No client assignments were found to remove.", 'info')
        
#         elif action == 'assign_project':
#             project_ids = request.form.getlist('project_ids[]')
#             if not project_ids:
#                 flash('Please select at least one project.', 'error')
#             else:
#                 assigned_count = 0
#                 for project_id in project_ids:
#                     project = Project.query.get(project_id)
#                     if project and project.is_active:  # Only assign active projects
#                         existing_assignment = EmployeeProjectAssignment.query.filter_by(
#                             employee_id=user.id, project_id=project.id
#                         ).first()
#                         if not existing_assignment:
#                             assignment = EmployeeProjectAssignment(employee_id=user.id, project_id=project.id)
#                             db.session.add(assignment)
#                             assigned_count += 1
#                 db.session.commit()
#                 if assigned_count > 0:
#                     flash(f"Assigned {user.name} to {assigned_count} project(s) successfully.", 'success')
#                 else:
#                     flash("No new projects were assigned (they may already be assigned or inactive).", 'info')
        
#         elif action == 'delete_project':
#             project_ids = request.form.getlist('project_ids[]')
#             if not project_ids:
#                 flash('Please select at least one project to remove.', 'error')
#             else:
#                 deleted_count = 0
#                 for project_id in project_ids:
#                     assignment = EmployeeProjectAssignment.query.filter_by(
#                         employee_id=user.id, project_id=project_id
#                     ).first()
#                     if assignment:
#                         db.session.delete(assignment)
#                         deleted_count += 1
#                 db.session.commit()
#                 if deleted_count > 0:
#                     flash(f"Removed {deleted_count} project(s) from {user.name} successfully.", 'success')
#                 else:
#                     flash("No project assignments were found to remove.", 'info')
    
#     # Get active users, clients, and projects
#     users = Employee.query.filter(
#         Employee.role.in_(['Employee', 'Manager']),
#         Employee.active == True
#     ).all()
    
#     clients = Client.query.filter_by(is_active=True).all()
#     projects = Project.query.filter_by(is_active=True).all()

#     return render_template('manage_assignments.html', 
#                          users=users, 
#                          clients=clients, 
#                          projects=projects, 
#                          user=current_user)
# def filter_active_assignments(assignments):
#     if not assignments:
#         return []
#     return [
#         assignment for assignment in assignments
#         if assignment.employee and assignment.employee.active
#     ]
    
# @app.route('/assignments-dashboard', methods=['GET'])
# def assignments_dashboard():
#     clients = Client.query.options(
#         joinedload(Client.projects)
#             .joinedload(Project.employee_assignments)
#             .joinedload(EmployeeProjectAssignment.employee)
#     ).filter_by(is_active=True).all()

#     for client in clients:
#         for project in client.projects:
#             project.employee_assignments = filter_active_assignments(project.employee_assignments)

#     return render_template('assignments_dashboard.html', clients=clients, user=current_user)


# @app.route('/employee-client-assignments', methods=['GET'])
# @login_required
# def employee_client_assignments():
#     if current_user.role not in ['HR', 'R_Manager']:
#         abort(403)

#     employees_data = []
#     employees = Employee.query.filter_by(active=True).all()
    
#     for employee in employees:
#         client_names = []
#         for assignment in employee.client_assignments:
#             if employee.is_active:
#                 client_names.append(assignment.client.name)
        
#         reporting_managers = []
#         if employee.reporting_managers:
#             reporting_managers = [mgr.name for mgr in employee.reporting_managers]
#         elif employee.reporting_manager:
#             reporting_managers = [employee.reporting_manager.name]
        
#         employees_data.append({
#             'name': employee.name,
#             'employee_id': employee.employee_id,
#             'clients': client_names if client_names else ['No client assigned'],
#             'skills': employee.skills or 'Not specified',
#             'reporting_managers': reporting_managers if reporting_managers else ['No manager assigned']
#         })
    
#     return render_template('employee_client_assignments.html', 
#                            employees_data=employees_data, 
#                            user=current_user)

# @app.route('/manage-clients', methods=['GET', 'POST'])
# @login_required
# def manage_clients():
#     if current_user.role not in ['Manager', 'HR', 'R_Manager']:
#         abort(403)
#     if request.method == 'POST':
#         action = request.form.get('action')
#         if action == 'add_client':
#             client_name = request.form.get('client_name')
#             if not client_name:
#                 flash('Client name is required.', 'error')
#                 return redirect(url_for('manage_clients'))
#             existing_client = Client.query.filter_by(name=client_name).first()
#             if existing_client:
#                 flash('Client already exists.', 'info')
#                 return redirect(url_for('manage_clients'))

#             new_client = Client(name=client_name)
#             db.session.add(new_client)
#             db.session.commit()
#             flash(f"Client '{client_name}' added successfully.", 'success')

#         elif action == 'add_projects_to_client':
#             client_id = request.form.get('client_id')
#             project_names = request.form.getlist('project_name[]') 
            
#             if not client_id or not project_names:
#                 flash('Both client and project names are required.', 'error')
#                 return redirect(url_for('manage_clients'))
            
#             client = Client.query.get(client_id)
#             if not client:
#                 flash('Invalid client selected.', 'error')
#                 return redirect(url_for('manage_clients'))
            
#             for project_name in project_names:
#                 if project_name.strip():  
#                     existing_project = Project.query.filter_by(name=project_name.strip(), client_id=client.id).first()
#                     if not existing_project:
#                         new_project = Project(name=project_name.strip(), client_id=client.id)
#                         db.session.add(new_project)
            
#             db.session.commit()
#             flash(f"Projects added to client '{client.name}' successfully.", 'success')

#         return redirect(url_for('manage_clients'))
#     clients = Client.query.all()
#     return render_template('manage_clients.html', clients=clients, user=current_user)
# @app.route('/change_assignments', methods=['GET', 'POST'])
# @login_required
# def change_assignments():
#     """Page for modifying, deleting, and reassigning clients/projects."""
#     if current_user.role not in ['Manager', 'HR']:
#         abort(403)
#         flash('Access restricted to managers and HR.', 'danger')
#         return redirect(url_for('index'))
#     if request.method == 'POST':
#         action = request.form.get('action')
#         if action == 'update_assignment':
#             user_id = request.form.get('user_id')
#             client_ids = request.form.getlist('client_ids[]')
#             project_ids = request.form.getlist('project_ids[]')
#             user = Employee.query.get(user_id)
#             if user:
#                 EmployeeClientAssignment.query.filter_by(employee_id=user.id).delete()
#                 for client_id in client_ids:
#                     client = Client.query.get(client_id)
#                     if client:
#                         new_assignment = EmployeeClientAssignment(employee_id=user.id, client_id=client.id)
#                         db.session.add(new_assignment)
#                 EmployeeProjectAssignment.query.filter_by(employee_id=user.id).delete()
#                 for project_id in project_ids:
#                     project = Project.query.get(project_id)
#                     if project:
#                         new_assignment = EmployeeProjectAssignment(employee_id=user.id, project_id=project.id)
#                         db.session.add(new_assignment)
#                 db.session.commit()
#                 flash(f"Updated assignments for {user.name} successfully.", 'success')
#         elif action == 'delete_project':
#             project_id = request.form.get('project_id')
#             project = Project.query.get(project_id)
#             if project:
#                 db.session.delete(project)
#                 db.session.commit()
#                 flash(f"Deleted project '{project.name}' successfully.", 'success')
#         elif action == 'delete_client':
#             client_id = request.form.get('client_id')
#             client = Client.query.get(client_id)
#             if client:
#                 db.session.delete(client)
#                 db.session.commit()
#                 flash(f"Deleted client '{client.name}' successfully.", 'success')
#     users = Employee.query.filter(Employee.role.in_(['Employee', 'Manager'])).all()
#     clients = Client.query.filter_by(is_active=True).all()
#     projects = Project.query.filter_by(is_active=True).all()

#     return render_template('change_assignments.html', users=users, clients=clients, projects=projects, user= current_user)
# @app.route('/manage_holidays', methods=['GET', 'POST'])
# @login_required
# def manage_holidays():
#     if current_user.role != 'HR':
#         abort(403)
#         flash('Access restricted to HR.', 'danger')
#         return redirect(url_for('index'))

#     if request.method == 'POST':
#         holiday_name = request.form.get('name')
#         holiday_date = request.form.get('date')

#         if not holiday_name or not holiday_date:
#             flash('Both name and date are required.', 'danger')
#             return redirect(url_for('manage_holidays'))

#         holiday_date = datetime.strptime(holiday_date, '%Y-%m-%d').date()
#         existing_holiday = Holiday.query.filter_by(date=holiday_date).first()
#         if existing_holiday:
#             flash(f"Holiday on {holiday_date} already exists: {existing_holiday.name}.", 'danger')
#             return redirect(url_for('manage_holidays'))

#         new_holiday = Holiday(name=holiday_name, date=holiday_date)
#         try:
#             db.session.add(new_holiday)
#             db.session.commit()
#             timesheets = Timesheet.query.filter_by(date=holiday_date).all()
#             for timesheet in timesheets:
#                 if timesheet.allow_editing:  
#                     timesheet.hours_worked = 0
#                     timesheet.remarks = "Holiday"
#             db.session.commit()

#             flash(f"Holiday '{holiday_name}' added successfully and timesheets updated!", 'success')
#         except Exception as e:
#             db.session.rollback()
#             flash(f"Error adding holiday: {e}", 'danger')

#     holidays = Holiday.query.order_by(Holiday.date).all()
#     return render_template('manage_holidays.html', holidays=holidays, user= current_user)
# @app.route('/delete_holiday/<int:holiday_id>', methods=['POST'])
# @login_required
# def delete_holiday(holiday_id):
#     if current_user.role != 'HR':
#         flash('Access restricted to HR.', 'danger')
#         return redirect(url_for('index'))

#     holiday = Holiday.query.get(holiday_id)
#     if not holiday:
#         flash('Holiday not found.', 'danger')
#         return redirect(url_for('manage_holidays'))

#     holiday_date = holiday.date
#     try:
#         db.session.delete(holiday)
#         db.session.commit()
#         timesheets = Timesheet.query.filter_by(date=holiday_date).all()
#         for timesheet in timesheets:
#             if timesheet.remarks == "Holiday":  
#                 timesheet.remarks = ""
#                 timesheet.hours_worked = None 
#         db.session.commit()

#         flash(f"Holiday '{holiday.name}' deleted successfully and timesheets updated!", 'success')
#     except Exception as e:
#         db.session.rollback()
#         flash(f"Error deleting holiday: {e}", 'danger')

#     return redirect(url_for('manage_holidays'))
# ###################################################################################################################

# @app.route('/set_approved_hours', methods=['GET', 'POST'])
# @login_required
# def set_approved_hours():
#     if current_user.role == ['R_Manager','HR']:
#      abort(403)
    
#     month_str = request.args.get('month', datetime.now().strftime('%Y-%m'))
#     try:
#         month_date = datetime.strptime(month_str, '%Y-%m')
#     except ValueError:
#         flash("Invalid month format.", "danger")
#         return redirect(url_for('set_approved_hours'))

#     year, month = month_date.year, month_date.month
#     filter_mode = request.args.get('filter', 'all')
#     current_month = datetime.now().strftime('%B %Y')

#     employees = Employee.query.filter(Employee.active == True).all()

#     # Attach assigned clients and projects to each employee
#     for emp in employees:
#         client_assignments = EmployeeClientAssignment.query.filter_by(employee_id=emp.id).all()
        
#         # ✅ FIXED: Avoid AttributeError by checking if assignment.client is not None
#         emp.clients = [assignment.client.name for assignment in client_assignments if assignment.client]

#         project_assignments = EmployeeProjectAssignment.query.filter_by(employee_id=emp.id).all()
        
#         # ✅ FIXED: Avoid AttributeError by checking if assignment.project is not None
#         emp.projects = [assignment.project.name for assignment in project_assignments if assignment.project]

#     finalized_map = {
#         f.employee_id: f.finalized_hours
#         for f in FinalizedMonthlyHours.query.filter_by(year=year, month=month).all()
#     }

#     start_date = datetime(year, month, 1)
#     end_date = (start_date.replace(day=28) + timedelta(days=4)).replace(day=1)

#     total_map = {}
#     for emp in employees:
#         timesheets = Timesheet.query.filter_by(employee_id=emp.id, is_draft=False)\
#                         .filter(Timesheet.date >= start_date, Timesheet.date < end_date).all()

#         total_hours = sum(ts.hours_worked or 0 for ts in timesheets if ts.remarks not in ['Leave', 'Holiday', 'Saturday', 'Sunday'])
#         total_map[emp.id] = total_hours

#     manual_ids = {
#         f.employee_id for f in FinalizedMonthlyHours.query.filter_by(year=year, month=month, manually_updated=True)
#     }
#     auto_ids = {
#         f.employee_id for f in FinalizedMonthlyHours.query.filter_by(year=year, month=month, manually_updated=False)
#     }

#     if filter_mode == 'manual':
#         employees = [e for e in employees if e.id in manual_ids]
#     elif filter_mode == 'auto':
#         employees = [e for e in employees if e.id in auto_ids]

#     if request.method == 'POST':
#         for emp in employees:
#             key = f"finalized_{emp.id}"
#             if key in request.form and request.form[key].strip() != '':
#                 try:
#                     hours = float(request.form[key])
#                     is_manual = True
#                 except ValueError:
#                     flash(f"Invalid hours value for {emp.name}", "warning")
#                     continue
#             else:
#                 hours = total_map.get(emp.id, 0)
#                 is_manual = False

#             existing = FinalizedMonthlyHours.query.filter_by(employee_id=emp.id, year=year, month=month).first()
#             if existing:
#                 existing.finalized_hours = hours
#                 existing.manually_updated = is_manual
#             else:
#                 db.session.add(FinalizedMonthlyHours(
#                     employee_id=emp.id,
#                     year=year,
#                     month=month,
#                     finalized_hours=hours,
#                     manually_updated=is_manual
#                 ))
#         db.session.commit()
#         flash("Finalized hours updated successfully.", "success")
#         return redirect(url_for('set_approved_hours', month=month_str, filter=filter_mode))

#     return render_template(
#         'set_approved_hours.html',
#         employees=employees,
#         user=current_user,
#         month_str=month_str,
#         year=year,
#         month=month,
#         current_month=current_month,
#         month_date=month_date,
#         calculated_hours=total_map,
#         finalized_hours=finalized_map,
#         filter_mode=filter_mode,
#         selected_clients={},        
#         selected_projects={}        
#     )


# scheduler.add_job(
#     _auto_approve_timesheets,
#     trigger="cron",
#     id="auto_approve_timesheets",
#     day=5,
#     hour=0,
#     minute=10,
#     timezone=timezone('Asia/Kolkata'),
#     replace_existing=True,
# )


# ##################################################################
# @app.route('/api/token', methods=['POST'])
# def get_token():
#     data = request.json
#     api_key = data.get('api_key')

#     if api_key != 'YOUR_SECRET_API_KEY':
#         return jsonify({"msg": "Invalid API Key"}), 401

#     access_token = create_access_token(identity='external_client')
#     return jsonify(access_token=access_token)


# @app.route('/api/clients_and_projects', methods=['GET'])
# @jwt_required()
# def clients_and_projects():
#     active_clients = Client.query.filter_by(is_active=True).all()

#     payload = {"clients": []}
#     for client in active_clients:
#         active_projects = [project for project in client.projects if project.is_active]

#         client_data = {
#             "client_id": client.id,
#             "client_name": client.name,
#             "projects": []
#         }

#         for project in active_projects:
#             client_data["projects"].append({
#                 "project_id": project.id,
#                 "project_name": project.name,
#             })

#         payload["clients"].append(client_data)

#     return jsonify(payload)

# @app.route('/api/timesheets_monthly_summary', methods=['GET'])
# @jwt_required()
# def timesheets_monthly_summary():
#     year = request.args.get("year", type=int)
#     month = request.args.get("month", type=int)
    
#     if not (year and month):
#         first = date.today().replace(day=1)
#         prev = first - relativedelta(months=1)
#         year, month = prev.year, prev.month

#     first_day = date(year, month, 1)
#     last_day = first_day + relativedelta(months=1) - timedelta(days=1)

#     ts_data = db.session.query(
#         Timesheet.employee_id,
#         Timesheet.client,
#         Timesheet.project,
#         func.sum(func.coalesce(Timesheet.hours_worked, 0)).label("total_hours")
#     ).filter(
#         Timesheet.is_draft.is_(False),
#         Timesheet.date.between(first_day, last_day)
#     ).group_by(
#         Timesheet.employee_id,
#         Timesheet.client,
#         Timesheet.project
#     ).all()

#     client_project_hours = defaultdict(lambda: defaultdict(lambda: {"total_hours": 0, "projects": defaultdict(float)}))
#     for eid, client, project, hours in ts_data:
#         client = client or "Unspecified Client"
#         project = project or "Unspecified Project"
#         client_project_hours[eid][client]["total_hours"] += float(hours)
#         client_project_hours[eid][client]["projects"][project] += float(hours)

#     leave_days_totals = defaultdict(float)
#     leave_dates_map = defaultdict(list)
#     leave_periods_map = defaultdict(list)

#     leave_reqs = LeaveRequest.query.filter(
#         LeaveRequest.status == "Approved",
#         or_(
#             LeaveRequest.start_date.between(first_day, last_day),
#             LeaveRequest.end_date.between(first_day, last_day),
#             and_(
#                 LeaveRequest.start_date <= first_day,
#                 LeaveRequest.end_date >= last_day
#             )
#         )
#     ).all()

#     DATE_FMT = "%d-%m-%Y"
#     for lr in leave_reqs:
#         start = max(lr.start_date, first_day)
#         end = min(lr.end_date, last_day)

#         leave_periods_map[lr.employee_id].append({
#             "start_date": lr.start_date.strftime(DATE_FMT),
#             "end_date": lr.end_date.strftime(DATE_FMT),
#         })

#         for i in range((end - start).days + 1):
#             day = start + timedelta(days=i)
#             fmt = day.strftime(DATE_FMT)
#             if lr.leave_type == "Half Day leave":
#                 leave_days_totals[lr.employee_id] += 0.5
#                 leave_dates_map[lr.employee_id].append(f"{fmt} (½)")
#             else:
#                 leave_days_totals[lr.employee_id] += 1
#                 leave_dates_map[lr.employee_id].append(fmt)

#     total_hours_sub = db.session.query(
#         Timesheet.employee_id.label("eid"),
#         func.sum(func.coalesce(Timesheet.hours_worked, 0)).label("total_hours")
#     ).filter(
#         Timesheet.is_draft.is_(False),
#         Timesheet.date.between(first_day, last_day)
#     ).group_by(Timesheet.employee_id).subquery()

#     rows = db.session.query(
#         Employee.id.label("eid"),
#         Employee.employee_id.label("emp_code"),
#         Employee.name,
#         func.coalesce(total_hours_sub.c.total_hours, 0).label("total_hours")
#     ).outerjoin(total_hours_sub, total_hours_sub.c.eid == Employee.id).all()

#     payload = {
#         "year": year,
#         "month": month,
#         "employees": []
#     }

#     for r in rows:
#         emp_clients = []
#         if r.eid in client_project_hours:
#             for client_name, info in client_project_hours[r.eid].items():
#                 for project_name, hours in info["projects"].items():
#                     emp_clients.append({
#                         "name": client_name,
#                         "project": {
#                             "name": project_name,
#                             "working_hours": hours
#                         }
#                     })

#         payload["employees"].append({
#             "employee_id": r.emp_code,
#             "employee_name": r.name,
#             "total_hours": float(r.total_hours),
#             "clients": emp_clients,
#             "leave_days": leave_days_totals.get(r.eid, 0.0),
#             "leave_periods": leave_periods_map.get(r.eid, []),
#             "leave_dates": leave_dates_map.get(r.eid, [])
#         })

#     return jsonify(payload)

# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()
#  app.run(host='0.0.0.0', port=8005, debug=True)

# ----------------------------------------------------------------------------------#


from collections import defaultdict
import uuid
from flask import Flask, get_flashed_messages, render_template, redirect, send_file, session, url_for, flash, request, jsonify
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
import pandas as pd
import pytz
from flask import abort
from sqlalchemy import and_, case, extract, func, or_
import logging
from logging.handlers import RotatingFileHandler
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from flask_jwt_extended import jwt_required
from dateutil.relativedelta import relativedelta
from calendar import monthrange
from datetime import datetime
from sqlalchemy.exc import SQLAlchemyError
from flask_login import UserMixin, LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import date, datetime, timedelta, timezone
from flask_mail import Mail, Message
import os,re
from flask_session import Session
from datetime import datetime, timezone
# from redis import Redis
from pytz import timezone
from sqlalchemy.orm import joinedload
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.events        import EVENT_JOB_EXECUTED, EVENT_JOB_ERROR
from pathlib import Path
import tempfile, pytz
###
from flask import Flask, render_template, request, flash, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from collections import defaultdict
from datetime import datetime
##



app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://acarsh_user:Acarsh%40123@127.0.0.1:3306/aaram_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAIL_SERVER'] = 'smtp-mail.outlook.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True       
app.config['MAIL_USERNAME'] = 'leavemanagement@adroitent.com'  
app.config['MAIL_PASSWORD'] = 'Adwelcome@123'  
app.config['MAIL_DEFAULT_SENDER'] = ('Leave Management System', 'leavemanagement@adroitent.com')
app.config['JWT_SECRET_KEY'] = 'super-secret-jwt-key'
jwt = JWTManager(app)
db = SQLAlchemy(app)
if not os.path.exists('logs'):
    os.mkdir('logs')

file_handler = RotatingFileHandler('logs/app.log', maxBytes=5 * 1024 * 1024, backupCount=5)
file_handler.setLevel(logging.INFO)

formatter = logging.Formatter(
    '[%(asctime)s] %(levelname)s in %(module)s: %(message)s'
)
file_handler.setFormatter(formatter)

app.logger.addHandler(file_handler)
app.logger.setLevel(logging.INFO)
app.logger.info('Application startup')
migrate = Migrate(app, db)
mail = Mail(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_USE_SIGNER'] = True
# app.config['SESSION_REDIS'] = Redis(host='localhost', port=6379)
Session(app)
employee_reporting_managers = db.Table('employee_reporting_managers',
    db.Column('employee_id', db.Integer, db.ForeignKey('employee.id'), primary_key=True),
    db.Column('manager_id', db.Integer, db.ForeignKey('employee.id'), primary_key=True)
)

employee_skills = db.Table('employee_skills',
    db.Column('employee_id', db.Integer, db.ForeignKey('employee.id'), primary_key=True),
    db.Column('skill_id',    db.Integer, db.ForeignKey('skill.id'),    primary_key=True)
)
 
class Skill(db.Model):
    id   = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
class Employee(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.String(10), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=True)
     #Key Cloak
    keycloak_id = db.Column(db.String(255), unique=True, nullable=True)
    auth_provider = db.Column(db.String(50), default="local")
    #Key Cloak
    role = db.Column(db.String(50), nullable=False)
    skills= db.Column(db.String(255), nullable=True)
    designation = db.Column(db.String(100))
    date_of_joining = db.Column(db.Date)
    leaves_taken = db.Column(db.Integer, default=0)
    region= db.Column(db.String(255), nullable=True)
    reporting_manager_id = db.Column(db.Integer, db.ForeignKey('employee.id')) 
    skills = db.relationship('Skill', secondary=employee_skills, backref='employees') 
    reporting_manager = db.relationship('Employee', remote_side=[id], backref='subordinates')
    reporting_managers = db.relationship('Employee',
        secondary=employee_reporting_managers,
        primaryjoin=(employee_reporting_managers.c.employee_id == id),
        secondaryjoin=(employee_reporting_managers.c.manager_id == id),
        backref='reportees'
    )
    active = db.Column(db.Boolean, default=True)
    password_reset_token = db.Column(db.String(36), nullable=True)
    token_created_at = db.Column(db.DateTime, nullable=True) 
# cd /home/vmahesh/leave_management
    assignments = db.relationship('EmployeeProjectAssignment', backref='employee')

    def set_password(self, password):
        """Hashes the password."""
        self.password_hash = generate_password_hash(password)

    # def check_password(self, password):
    #     """Checks if the given password matches the hash."""
    #     return check_password_hash(self.password_hash, password)
    
    def check_password(self, password):
        if self.password_hash is None:
            return False
        return check_password_hash(self.password_hash, password)
    
    def generate_reset_token(self):
        self.password_reset_token = str(uuid.uuid4())
        from datetime import datetime, timezone
        self.token_created_at = datetime.utcnow().replace(tzinfo=timezone.utc)
    @property
    def is_active(self):
        return self.active if self.active is not None else True
    @property
    def status(self):
        active_value = self.active if self.active is not None else True
        return "Active" if active_value else "Deactivated"

    def __repr__(self):
        return f'<Employee {self.name}>'

class LeaveRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    leave_type = db.Column(db.String(50), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    reason = db.Column(db.String(1000))
    client = db.Column(db.String(100), nullable=True)
    status = db.Column(db.String(50), default='Pending')
    rejection_reason = db.Column(db.String(255), nullable=True)
    manager_id = db.Column(db.Integer, nullable=True)

    employee = db.relationship('Employee', backref='leave_requests')

    def __repr__(self):
        return f'<LeaveRequest {self.id}>'
# Not getting rejected 
# leaves column in view timesheets
class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    is_present = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f'<Attendance {self.employee_id} on {self.date}>'
 
class Timesheet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    client = db.Column(db.String(100), nullable=True)
    project = db.Column(db.String(100), nullable=True)
    hours_worked = db.Column(db.Float, nullable=True)
    remarks = db.Column(db.String(255), nullable=True)
    submitted_date = db.Column(db.Date, default=datetime.now)
    status = db.Column(db.String(10), default='Pending')
    allow_editing = db.Column(db.Boolean, default=False)
    manager_remarks = db.Column(db.String(255))
    employee = db.relationship('Employee', backref='timesheets')
    is_draft = db.Column(db.Boolean, default=False)
    last_modified = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    def __repr__(self):
        return f"<Timesheet {self.date} - {self.employee.name}>"

class BackfillPermission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    month = db.Column(db.Integer, nullable=False)
    year = db.Column(db.Integer, nullable=False)
    enabled_by = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    enabled_at = db.Column(db.DateTime, nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    
    employee = db.relationship('Employee', foreign_keys=[employee_id])
    enabled_by_user = db.relationship('Employee', foreign_keys=[enabled_by])

class FinalizedMonthlyHours(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    month = db.Column(db.Integer, nullable=False)
    manually_updated= db.Column(db.Boolean, default=False)
    finalized_hours = db.Column(db.Float, nullable=False)

    __table_args__ = (db.UniqueConstraint('employee_id', 'year', 'month', name='_emp_month_final_uc'),)

class Client(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    projects = db.relationship('Project', backref='parent_client', lazy=True)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('client.id'))
    is_active = db.Column(db.Boolean, default=True)
    employee_assignments = db.relationship('EmployeeProjectAssignment', backref='project')

class EmployeeProjectAssignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'))
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'))

class EmployeeClientAssignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('client.id'), nullable=False)
    employee = db.relationship('Employee', backref='client_assignments')
    client = db.relationship('Client', backref='employee_assignments')

class Holiday(db.Model):
    __tablename__ = 'holidays'
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, unique=True)
    name = db.Column(db.String(100), nullable=False)

@app.errorhandler(403)
def forbidden(e):
    return render_template('403.html', message="You don't have permission to access this page."), 403
# ------------------------------------------------------------------
#  Scheduler: auto-approve on the 5th 00:10 IST + logging
# ------------------------------------------------------------------
IST       = pytz.timezone("Asia/Kolkata")
FLAG_DIR  = Path(tempfile.gettempdir()) / "lms_auto_flags"
FLAG_DIR.mkdir(parents=True, exist_ok=True)

scheduler = BackgroundScheduler(timezone=IST)

def _log_job_event(event):
    if event.exception:
        app.logger.error("Scheduler job crashed", exc_info=event.exception)
    else:
        app.logger.info("Scheduler job finished OK")

scheduler.add_listener(_log_job_event,
                       EVENT_JOB_EXECUTED | EVENT_JOB_ERROR)

def _auto_approve_timesheets():
    with app.app_context():
        today = datetime.now(IST)
        flag_path = FLAG_DIR / f"auto_approved_{today:%Y_%m}.flag"
        if flag_path.exists():
            return

        start_month = datetime(today.year, today.month, 1, tzinfo=IST)
        end_month   = (start_month.replace(day=28) + timedelta(days=4)).replace(day=1)

        active_ids = [e.id for e in Employee.query.filter(Employee.active.is_(True))]
        pending_ts = Timesheet.query.filter(
            Timesheet.employee_id.in_(active_ids),
            Timesheet.date >= start_month,
            Timesheet.date < end_month,
            Timesheet.status == "Pending",
            Timesheet.is_draft.is_(False),
            Timesheet.remarks != "Leave",
        ).all()

        for ts in pending_ts:
            ts.status = "Approved"
        db.session.commit()

        flag_path.write_text(today.strftime("%Y-%m-%d %H:%M:%S"))
        app.logger.info("[AUTO-APPROVAL] Approved %d timesheets for %s",
                        len(pending_ts), today.strftime("%B %Y"))

def send_email(to, subject, template, **kwargs):
    #"""Send dynamic emails using Flask-Mail."""
    msg = Message(subject, recipients=[to])
    msg.html = render_template(template, **kwargs)
    try:
        mail.send(msg)
        print(f"Email sent to {to}")
        app.logger.info(f'Email sent to {to}')
    except Exception as e:
        print(f"Error sending email: {e}")
        app.logger.info(f"Error sending email: {e}")

@login_manager.user_loader
def load_user(user_id):
    return Employee.query.get(int(user_id))

@app.route('/')
def index():
     return redirect(url_for('keycloak_login'))

@app.route('/admin_panel', methods=['GET', 'POST'])
@login_required
def admin_panel():
    if current_user.role not in ['HR', 'Admin']:
        abort(403)
        flash("you cannot view this page", 'danger')
        
    search_query = request.args.get('search', '').lower()

    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        role = request.form.get('role')
        region = request.form.get('Region')
        employee_id = request.form.get('employee_id')
        skills=request.form.get('skills')
        reporting_manager_ids = request.form.getlist('reporting_manager')
        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(email_pattern, email):
            flash('Invalid email format.', 'danger')
            return redirect(url_for('admin_panel'))
        existing_user = Employee.query.filter(
            (Employee.email == email) | (Employee.employee_id == employee_id)
        ).first()
        if existing_user:
            flash('This email or Employee ID is already registered.', 'danger')
            return redirect(url_for('admin_panel'))
        reporting_managers = []
        if reporting_manager_ids:
            reporting_managers = Employee.query.filter(Employee.id.in_(reporting_manager_ids)).all()
            for mgr in reporting_managers:
                if mgr.role not in ['Manager', 'R_Manager']:
                    flash('Invalid reporting manager selected.', 'danger')
                    return redirect(url_for('admin_panel'))
        new_user = Employee(
            name=name,
            email=email,
            role=role,
            region=region,
            employee_id=employee_id,
            skills=skills,
            reporting_managers=reporting_managers,
            date_of_joining=datetime.now()
        )
        new_user.generate_reset_token()
        try:
            db.session.add(new_user)
            db.session.commit()
            hardcoded_base_url = "http://aaram.adroitent.ai:8000/" 
            reset_url = f"{hardcoded_base_url}{url_for('reset_password', token=new_user.password_reset_token)}"
            app.logger.info(f"Generated Reset URL: {reset_url}")
            try:
                send_email(
                    to=new_user.email,
                    subject="Set Your Password",
                    template="emails/set_password.html",
                    user=new_user,
                    reset_url=reset_url
                )
                flash(f'Account created! A password setup email has been sent to {new_user.email}.', 'success')
            except Exception as e:
                flash(f"Error sending password setup email: {e}", "danger")
                app.logger.info(f"Error sending password setup email: {e}", "danger")
                app.logger.error(f"Error sending email: {e}")
        except Exception as e:
            db.session.rollback()
            flash(f'Error creating account: {e}', 'danger')
            app.logger.info(f'Error creating account: {e}')
    if search_query:
        employees = Employee.query.filter(
            (Employee.name.ilike(f'%{search_query}%')) |
            (Employee.email.ilike(f'%{search_query}%')) |
            (Employee.role.ilike(f'%{search_query}%'))
        ).all()
    else:
        employees = Employee.query.all()
    employees.sort(key=lambda x: x.name.lower())
    roles = ['Manager', 'R_Manager']
    managers = Employee.query.filter(Employee.role.in_(roles)).all()
    messages = get_flashed_messages(with_categories=True)

    return render_template('admin_panel.html', messages=messages, employees=employees, managers=managers, search_query=search_query)
@app.route('/edit_employee/<int:employee_id>', methods=['GET', 'POST'], endpoint='edit_employee_page')
@login_required
def edit_employee(employee_id):
    if current_user.role not in ['HR','Admin']:
        abort(403)
    employee = Employee.query.get(employee_id)
    if not employee:
        flash(f"No employee found with ID {employee_id}", "danger")
        return redirect(url_for('admin_panel'))
    
    if request.method == 'POST':
        # Get the new employee ID from the form
        new_employee_id = request.form.get('employee_id', employee.employee_id)
        
        # Check for duplicate employee_id if it has changed
        if new_employee_id != employee.employee_id:
            with db.session.no_autoflush:
                existing_employee = Employee.query.filter_by(employee_id=new_employee_id).first()
                if existing_employee:
                    flash('Employee ID already exists for another employee.', 'danger')
                    return redirect(url_for('edit_employee_page', employee_id=employee.id))
        
        # Update the employee details
        employee.employee_id = new_employee_id
        employee.name = request.form.get('name', employee.name)
        employee.email = request.form.get('email', employee.email)
        employee.role = request.form.get('role', employee.role)
        employee.region = request.form.get('region', employee.region)
        employee.skills = request.form.get('skills', employee.skills)
        
        # Update reporting managers if provided
        reporting_manager_ids = request.form.getlist('reporting_manager')
        if reporting_manager_ids:
            try:
                reporting_manager_ids = [int(rid) for rid in reporting_manager_ids if rid != '']
            except Exception as e:
                flash('Invalid reporting manager selection.', 'danger')
                return redirect(url_for('edit_employee_page', employee_id=employee.id))
            employee.reporting_managers = Employee.query.filter(Employee.id.in_(reporting_manager_ids)).all()
        else:
            employee.reporting_managers = []
        
        try:
            db.session.commit()
            flash(f"Employee {employee.name} updated successfully!", "success")
        except Exception as e:
            db.session.rollback()
            flash(f"Error updating employee: {e}", "danger")
        return redirect(url_for('admin_panel'))
    
    roles = ['Manager', 'R_Manager']
    managers = Employee.query.filter(Employee.role.in_(roles)).all()
    return render_template('edit_employee.html', employee=employee, managers=managers)

@app.route('/delete_employee/<int:employee_id>', methods=['POST'], endpoint='delete_employee')
@login_required
def delete_employee(employee_id):
    if current_user.role not in ['HR', 'Admin']:
        abort(403)
    employee = Employee.query.get(employee_id)
    if not employee:
        flash(f"No employee found with ID {employee_id}", "danger")
        return redirect(url_for('admin_panel'))    
    try:
        employee.active = False  
        db.session.commit()
        flash(f"Employee {employee.name} deactivated successfully!", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Error deactivating employee: {e}", "danger")
    
    return redirect(url_for('admin_panel'))

@app.route('/send_reset_password_email/<int:employee_id>', methods=['POST'])
def send_reset_password_email(employee_id):
    employee = Employee.query.get(employee_id)
    if not employee:
        flash("Employee not found.", "danger")
        return redirect(url_for('admin_panel'))

    employee.generate_reset_token()
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash(f"Error generating reset token: {e}", "danger")
        return redirect(url_for('admin_panel'))
    reset_link = url_for('reset_password', token=employee.password_reset_token, _external=True)

    msg = Message(
        subject="Password Reset Request",
        recipients=[employee.email],
        html=render_template('emails/password_reset.html', employee=employee, reset_link=reset_link)
    )
    try:
        mail.send(msg)
        flash(f"Password reset email sent to {employee.email}.", "success")
    except Exception as e:
        flash(f"Error sending email: {e}", "danger")

    return redirect(url_for('admin_panel'))
@app.route('/reset_password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    employee = Employee.query.filter_by(password_reset_token=token).first()
    if not employee:
        flash("Invalid or expired reset token.", "danger")
        return redirect(url_for('login'))
    token_age = datetime.utcnow() - employee.token_created_at
    if token_age.total_seconds() > 86400: 
        flash("Reset token has expired. Please request a new one.", "danger")
        return redirect(url_for('forgot_password'))

    if request.method == 'POST':
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')

        if not new_password or not confirm_password:
            flash('Both password fields are required.', 'danger')
            return redirect(url_for('reset_password', token=token))

        if new_password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return redirect(url_for('reset_password', token=token))
        employee.set_password(new_password) 
        employee.password_reset_token = None
        employee.token_created_at = None
        try:
            db.session.commit()
            flash('Password reset successfully. Please login.', 'success')
            return redirect(url_for('login'))
        except Exception as e:
            db.session.rollback()
            flash(f"Error resetting password: {e}", "danger")

    return render_template('reset_password.html', employee=employee)

def send_email_with_timeout(to, subject, template, timeout=5, **kwargs):
    """Send email with timeout and proper error handling"""
    try:
        import socket
        original_timeout = socket.getdefaulttimeout()
        socket.setdefaulttimeout(timeout)
        
        send_email(
            to=to,
            subject=subject,
            template=template,
            **kwargs
        )
        return True, "Email sent successfully"
    except (socket.timeout, socket.error) as e:
        return False, f"Network error: {e}"
    except Exception as e:
        return False, f"Email error: {e}"
    finally:
        if 'original_timeout' in locals():
            socket.setdefaulttimeout(original_timeout)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = Employee.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('dashboard'))

        else:
            flash('Login failed. Check your email or password.', 'login_danger')
    
    messages = get_flashed_messages(with_categories=True)
    return render_template('login.html', messages=messages)

@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form.get('email')
        employee = Employee.query.filter_by(email=email).first()

        if not employee:
            flash("No account found with that email address.", "forgot_danger")
            return redirect(url_for('forgot_password'))
        employee.generate_reset_token()
        try:
            db.session.commit()
            reset_url = url_for('reset_password', token=employee.password_reset_token, _external=True)
            
            app.logger.info(f"Generated reset URL: {reset_url}")
            
            send_email(
                to=employee.email,
                subject="Reset Your Password",
                template="emails/reset_password.html",
                reset_url=reset_url
            )
            flash("A password reset link has been sent to your email address.", "forgot_success")
            return redirect(url_for('login'))
        except Exception as e:
            db.session.rollback()
            app.logger.error(f"Error sending reset email: {e}")
            flash(f"Error sending reset email: {e}", "forgot_danger")
    messages = get_flashed_messages(with_categories=True)
    print("Debug messages:", messages)
    return render_template('forgot_password.html', messages=messages)
# Dashboards
@app.route('/dashboard')
@login_required
def dashboard():
    role = current_user.role.lower()
    if role == 'manager':
        return render_template('dashboard.html', user=current_user)
    elif role == 'employee':
        return render_template('dashboard.html', user=current_user)
    elif role == 'hr':
        return render_template('dashboard.html', user=current_user)
    elif role == 'r_manager':
        return render_template('dashboard.html', user=current_user)
    else:
        return render_template('admin_dashboard.html', user=current_user)
# Route to logout
@app.route('/logout', methods=['GET', 'POST'])
@login_required
def logout():
    logout_user()

    keycloak_logout_url = (
        f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/logout"
        f"?client_id={KEYCLOAK_CLIENT_ID}"
        f"&post_logout_redirect_uri=http://13.127.101.147:8005/login/keycloak"  # Changed this line
    )

    return redirect(keycloak_logout_url)
@app.route('/apply_leave', methods=['GET', 'POST'])
@login_required
def apply_leave():
    employee = current_user
    client = None
    assigned_clients = [assignment.client for assignment in employee.client_assignments]
    
    if request.method == 'POST':
        start_date = request.form.get('start_date')
        end_date = request.form.get('end_date')
        reason = request.form.get('reason')
        leave_type = request.form.get('leave_type')
        client = request.form.get('client') if len(assigned_clients) > 1 else (assigned_clients[0].name if assigned_clients else None)
        
        try:
            # Your existing validation code...
            MAX_REASON_LENGTH = 1000
            if len(reason) > MAX_REASON_LENGTH:
                flash(f'Leave reason is too long. Please limit your explanation to {MAX_REASON_LENGTH} characters.', 'apply_leave_danger')
                return redirect(url_for('apply_leave'))
            
            start_date_parsed = datetime.strptime(start_date, '%Y-%m-%d')
            end_date_parsed = datetime.strptime(end_date, '%Y-%m-%d')
            
            if start_date_parsed > end_date_parsed:
                flash('Start date cannot be after the end date.', 'apply_leave_danger')
                return redirect(url_for('apply_leave'))
            
            current_date = start_date_parsed
            while current_date <= end_date_parsed:
                if current_date.weekday() in [5, 6]:
                    flash('Leave cannot be applied for Saturdays or Sundays.', 'apply_leave_warning')
                    return redirect(url_for('apply_leave'))
                current_date += timedelta(days=1)
                
            overlapping_leave = LeaveRequest.query.filter(
                LeaveRequest.employee_id == employee.id,
                LeaveRequest.start_date <= end_date_parsed,
                LeaveRequest.client == client,
                LeaveRequest.end_date >= start_date_parsed,
                LeaveRequest.status != 'cancelled'
            ).first()
            
            if overlapping_leave:
                flash('You already have a leave request overlapping with these dates.', 'apply_leave_warning')
                return redirect(url_for('apply_leave'))
            
            # Create and save leave request first
            leave_request = LeaveRequest(
                employee_id=employee.id,
                leave_type=leave_type,
                client=client,
                start_date=start_date_parsed,
                end_date=end_date_parsed,
                reason=reason
            )
            db.session.add(leave_request)
            db.session.commit()
            
            reporting_managers = employee.reporting_managers
            email_success = True
            
            if reporting_managers:
                for mgr in reporting_managers:
                    try:
                        send_email(
                            to=mgr.email,
                            subject='New Leave Request Submitted',
                            template='emails/leave_request_notification.html',
                            manager=mgr,
                            employee=employee,
                            leave_request=leave_request
                        )
                    except Exception as e:
                        print(f"Failed to send email to {mgr.email}: {e}")
                        email_success = False
                
                if email_success:
                    flash('Leave request submitted successfully and notification sent to your reporting managers.', 'apply_leave_success')
                else:
                    flash('Leave request submitted successfully, but some email notifications failed.', 'apply_leave_warning')
            else:
                flash('Leave request submitted, but no reporting manager found to notify.', 'apply_leave_warning')
                
        except Exception as e:
            db.session.rollback()
            flash(f'An unexpected error occurred: {e}', 'apply_leave_danger')
    
    messages = get_flashed_messages(with_categories=True)
    return render_template('apply_leave.html', employee=employee, messages=messages, user=current_user, client=client, assigned_clients=assigned_clients)
@app.route('/view_leaves')
@login_required
def view_leaves():
    if current_user.role in ['Manager', 'R_Manager']:
        reporting_employees = (
            db.session.query(Employee)
            .join(employee_reporting_managers, Employee.id == employee_reporting_managers.c.employee_id)
            .filter(employee_reporting_managers.c.manager_id == current_user.id)
            .all()
        )
        reporting_employee_ids = [emp.id for emp in reporting_employees]
        #reporting_employee_ids.append(current_user.id)
        leaves = LeaveRequest.query.filter(
            LeaveRequest.employee_id.in_(reporting_employee_ids)
        ).order_by(
            case(
                (LeaveRequest.status == 'Pending', 1),
                (LeaveRequest.status == 'Approved', 2),
                (LeaveRequest.status == 'Rejected', 3),
                else_=4
            ),
            LeaveRequest.start_date.desc()  
        ).all()
       
        return render_template('view_leaves.html', leaves=leaves, user=current_user)
    else:
        leaves = LeaveRequest.query.filter_by(employee_id=current_user.id)\
                                   .order_by(LeaveRequest.start_date.desc()).all()
        return render_template('view_employee_leaves.html', leaves=leaves, user=current_user) 
@app.route('/view_my_leaves')
@login_required
def view_my_leaves():
    leaves = LeaveRequest.query.filter_by(employee_id=current_user.id)\
                               .order_by(LeaveRequest.start_date.desc()).all()
    return render_template('view_employee_leaves.html', leaves=leaves, user=current_user)

@app.route('/approve_leave/<int:leave_id>', methods=['POST'])
@login_required
def approve_leave(leave_id):
    if current_user.role not in ['Manager', 'R_Manager']:
        flash('You do not have permission to approve leaves.', 'approve_leave_danger')
        return redirect(url_for('index'))
    
    leave_request = LeaveRequest.query.get(leave_id)
    if not leave_request:
        flash('Leave request not found.', 'approve_leave_danger')
        return redirect(url_for('view_leaves'))
    
    # Update status first
    leave_request.status = 'Approved'
    db.session.commit()
    try:
        import socket
        socket.setdefaulttimeout(5)
        
        send_email(
            to=leave_request.employee.email,
            subject='Leave Request Approved',
            template='emails/leave_approval_notification.html',
            leave_request=leave_request,
            employee=leave_request.employee  
        )
        flash('Leave approved successfully, and notification sent!', 'approve_leave_success')
    except (socket.timeout, socket.error, Exception) as e:
        print(f"Error sending email: {e}")
        flash('Leave approved successfully, but email notification could not be sent due to network issues.', 'approve_leave_warning')
    
    return redirect(url_for('view_leaves'))

@app.route('/reject_leave/<int:leave_id>', methods=['POST'])
@login_required
def reject_leave(leave_id):
    if current_user.role not in ['Manager', 'R_Manager']:
        flash('You do not have permission to reject leaves.', 'reject_leave_danger')
        return redirect(url_for('view_leaves'))
    
    leave_request = LeaveRequest.query.get(leave_id)
    if not leave_request:
        flash('Leave request not found.', 'danger')
        return redirect(url_for('view_leaves'))
    
    rejection_reason = request.form.get('rejection_reason')
    if not rejection_reason:
        flash('Rejection reason is required.', 'danger')
        return redirect(url_for('view_leaves'))
    
    # Update status first
    leave_request.status = 'Rejected'
    leave_request.rejection_reason = rejection_reason
    db.session.commit()
    
    # Try to send email with timeout
    try:
        import socket
        socket.setdefaulttimeout(5)  # 5 second timeout
        
        send_email(
            to=leave_request.employee.email,
            subject='Leave Request Rejected',
            template='emails/leave_rejection_notification.html',
            leave_request=leave_request,
            employee=leave_request.employee,  
            rejection_reason=rejection_reason
        )
        flash('Leave rejected successfully, and notification sent!', 'reject_leave_success')
    except (socket.timeout, socket.error, Exception) as e:
        print(f"Error sending email: {e}")
        flash('Leave rejected successfully, but email notification could not be sent due to network issues.', 'reject_leave_warning')

    return redirect(url_for('view_leaves'))
@app.route('/approved_leaves', methods=['GET'])
@login_required
def approved_leaves():
    if current_user.role not in ['HR', 'R_Manager']:
        flash('Only HR personnel can access this page.', 'danger')
        return redirect(url_for('index'))
   
    month = request.args.get('month', type=int)
    year = request.args.get('year', type=int)
    query = LeaveRequest.query.filter(LeaveRequest.status.in_(['Approved', 'Cancelled']))
   
    if month is not None:
        query = query.filter(extract('month', LeaveRequest.start_date) == month)
    if year is not None:
        query = query.filter(extract('year', LeaveRequest.start_date) == year)
   
    approved_leaves = query.order_by(LeaveRequest.start_date.desc()).all()
   
    for leave in approved_leaves:
        normalized_leave_type = str(leave.leave_type).lower().strip()
       
        if normalized_leave_type == 'half day':
            leave.display_leave_type = 'Half Day Leave'
        else:
            leave.display_leave_type = 'Full Day Leave'
   
    return render_template('approved_leaves.html', approved_leaves=approved_leaves, user=current_user)
@app.route('/cancel_leave/<int:leave_id>', methods=['POST'])
@login_required
def cancel_leave(leave_id):
    leave = LeaveRequest.query.get_or_404(leave_id)
    
    if leave.employee_id != current_user.id and current_user.role not in ['Manager', 'R_Manager', 'HR']:
        flash('You are not authorized to cancel this leave.', 'danger')
        return redirect(url_for('view_leaves'))

    if (current_user.role == 'Manager' and 
        leave.status != 'Pending' and 
        leave.employee_id != current_user.id):
        flash('Managers can only cancel pending leaves.', 'warning')
        return redirect(url_for('view_leaves'))
    
    if leave.status not in ['Pending', 'Approved']:
        flash('This leave cannot be cancelled.', 'warning')
        return redirect(url_for('view_leaves'))
    
    try:
        is_employee_canceling = (leave.employee_id == current_user.id and current_user.role == 'Employee')
        is_manager_canceling = (current_user.role in ['Manager', 'R_Manager'] and not is_employee_canceling)
        
        if leave.status == 'Pending':
            leave.status = 'Cancelled'
            db.session.commit()
            
            if is_manager_canceling:

                try:
                  
                    send_email(
                        to=leave.employee.email,
                        subject='Your Pending Leave Has Been Cancelled',
                        template='emails/employee_leave_cancellation_notification.html',
                        employee=leave.employee,
                        leave_request=leave,
                        cancelled_by=current_user,
                        now=datetime.now()
                    )
                    flash('Pending leave cancelled and employee notified.', 'success')
                except Exception as e:
                    print(f"Failed to send email to employee: {str(e)}")
                    flash('Leave cancelled but failed to notify employee.', 'warning')
            else:
                flash('Pending leave has been cancelled.', 'success')
                
        elif leave.status == 'Approved':
          
            if current_user.role == 'Manager':
                flash('Managers cannot cancel approved leaves.', 'warning')
                return redirect(url_for('view_leaves'))
                
            leave.status = 'Cancelled'
            db.session.commit()
            
            if is_employee_canceling:
              
                admin_recipients = []
            
                reporting_managers = leave.employee.reporting_managers
                admin_recipients.extend([(mgr.email, mgr) for mgr in reporting_managers])
                
                hr_personnel = current_user.query.filter_by(role='HR').all()
                admin_recipients.extend([(hr.email, hr) for hr in hr_personnel])
                
                unique_admin_recipients = {email: user for email, user in admin_recipients}
                
                admin_emails_sent = 0
                for email, recipient_user in unique_admin_recipients.items():
                    try:
                        send_email(
                            to=email,
                            subject=f'Leave Cancellation: {leave.employee.name}',
                            template='emails/admin_leave_cancellation_notification.html',
                            recipient=recipient_user,
                            employee=leave.employee,
                            leave_request=leave,
                            cancelled_by=current_user,
                            now=datetime.now()
                        )
                        admin_emails_sent += 1
                    except Exception as e:
                        print(f"Failed to send admin notification to {email}: {str(e)}")
                try:
                    send_email(
                        to=leave.employee.email,
                        subject='Your Leave Has Been Cancelled',
                        template='emails/employee_leave_cancellation_notification.html',
                        employee=leave.employee,
                        leave_request=leave,
                        now=datetime.now()
                    )
                    employee_notified = True
                except Exception as e:
                    print(f"Failed to send employee notification: {str(e)}")
                    employee_notified = False
            
                messages = []
                if admin_emails_sent > 0:
                    messages.append(f'Notifications sent to {admin_emails_sent} admin(s)')
                messages.append('Employee notified' if employee_notified else 'Failed to notify employee')
                flash('Leave cancelled. ' + ', '.join(messages) + '.', 'success' if admin_emails_sent > 0 or employee_notified else 'warning')
            else:

                try:
                    send_email(
                        to=leave.employee.email,
                        subject='Your Leave Has Been Cancelled',
                        template='emails/employee_leave_cancellation_notification.html',
                        employee=leave.employee,
                        leave_request=leave,
                        cancelled_by=current_user,
                        now=datetime.now()
                    )
                    flash('Leave cancelled and employee notified.', 'success')
                except Exception as e:
                    print(f"Failed to send email to employee: {str(e)}")
                    flash('Leave cancelled but failed to notify employee.', 'warning')
    
    except Exception as e:
        print(f"Error cancelling leave: {str(e)}")
        db.session.rollback()
        flash('An error occurred while cancelling the leave.', 'danger')
    
    return redirect(url_for('view_leaves'))

@app.route('/employee_timesheets', methods=['GET'])
@login_required
def employee_timesheets():
    if current_user.role not in ['Manager','Employee']:
        abort(403)
        flash('Only employees can access this page.', 'danger')
        return redirect(url_for('index'))
    timesheets = Timesheet.query.filter_by(employee_id=current_user.id).all()
    from collections import defaultdict
    timesheets_by_month = defaultdict(list)
    current_month_rejected = False
    for ts in timesheets:
        month = ts.date.strftime('%B %Y')
        timesheets_by_month[month].append(ts)
        if (
            month == datetime.now().strftime('%B %Y') 
            and ts.status == 'Rejected'
        ):
            current_month_rejected = True
    current_month = datetime.now().strftime('%B %Y')
    available_backfills = BackfillPermission.query.filter_by(
        employee_id=current_user.id,
        is_active=True
    ).all()

    has_current_month_timesheet = (
        current_month in timesheets_by_month and 
        all(ts.status in ['Submitted', 'Pending'] for ts in timesheets_by_month[current_month])
    )
    messages=get_flashed_messages(with_categories=True)
    
    return render_template(
        'employee_timesheets.html',
        timesheets_by_month=timesheets_by_month,
        has_current_month_timesheet=has_current_month_timesheet,
        current_month=current_month,
        current_month_rejected=current_month_rejected,
        datetime=datetime,
        user=current_user,
        available_backfills=available_backfills,
        messages=messages
    )
###########################################################################
    
# Key Cloak
KEYCLOAK_URL='http://3.108.139.110'
KEYCLOAK_REALM='Adroitent'
KEYCLOAK_CLIENT_ID='intraapps'
KEYCLOAK_CLIENT_SECRET='7VtHOGsdixP4tBd0fXvFQwK7TLYmvq6U'
KEYCLOAK_REDIRECT_URL='http://13.127.101.147:8005/auth/keycloak/callback'

@app.route('/login/keycloak')
def keycloak_login():
    # redirect_uri = url_for('keycloak_callback', _external=True)
    redirect_uri = "http://13.127.101.147:8005/auth/keycloak/callback"


    auth_url = (
        f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/auth"
        f"?client_id={KEYCLOAK_CLIENT_ID}"
        f"&response_type=code"
        f"&scope=openid email profile"
        f"&redirect_uri={redirect_uri}"
    )

    return redirect(auth_url)
import requests
# @app.route('/auth/keycloak/callback')
# def keycloak_callback():
#     code = request.args.get('code')
#     if not code:
#         abort(401)
#  redirect_uri = "http://13.127.222.213:8005/auth/keycloak/callback" 
#     # Exchange code for token
#     token_resp = requests.post(
#         f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/token",
#         data={
#             "grant_type": "authorization_code",
#             "client_id": KEYCLOAK_CLIENT_ID,
#             "client_secret": KEYCLOAK_CLIENT_SECRET,
#             "code": code,
#             "redirect_uri": redirect_uri 
#         }
#     )


@app.route('/auth/keycloak/callback')
def keycloak_callback():
    code = request.args.get('code')
    if not code:
        abort(401)

    redirect_uri = "http://13.127.101.147:8005/auth/keycloak/callback"

    # Exchange code for token
    token_resp = requests.post(
        f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/token",
        data={
            "grant_type": "authorization_code",
            "client_id": KEYCLOAK_CLIENT_ID,
            "client_secret": KEYCLOAK_CLIENT_SECRET,
            "code": code,
            "redirect_uri": redirect_uri
        }
    )

    token_data = token_resp.json()
    access_token = token_data["access_token"]

    
    # Get user info
    userinfo = requests.get(
        f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}/protocol/openid-connect/userinfo",
        headers={"Authorization": f"Bearer {access_token}"}
    ).json()

    email = userinfo.get("email")
    keycloak_id = userinfo.get("sub")
    name = userinfo.get("name")

    # 🔑 Map to Employee table
    user = Employee.query.filter_by(email=email).first()

    if not user:
        # First-time SSO user → create employee
        user = Employee(
            email=email,
            name=name,
            keycloak_id=keycloak_id,
            auth_provider="keycloak",
            role="employee",  # default
            active=True
        )
        db.session.add(user)
    else:
        # Existing user → link Keycloak
        user.keycloak_id = keycloak_id
        user.auth_provider = "keycloak"

    db.session.commit()

    if not user.active:
        abort(403)

    login_user(user)
    return redirect(url_for("dashboard"))

#key Cloak
@app.route('/fill_timesheet', methods=['GET', 'POST'])
@app.route('/fill_timesheet/<int:backfill_month>/<int:backfill_year>', methods=['GET', 'POST'])
@login_required
def fill_timesheet(backfill_month=None, backfill_year=None):
    if current_user.role not in ['Manager', 'Employee']:
        abort(403)
        flash('Only employees and managers can access this page.', 'danger')
        return redirect(url_for('index'))

    current_date = datetime.now()
    is_backfill = bool(backfill_month and backfill_year)
    
    if is_backfill:
        permission = BackfillPermission.query.filter_by(
            employee_id=current_user.id,
            month=backfill_month,
            year=backfill_year,
            is_active=True
        ).first()
        
        if not permission:
            flash('No permission to fill timesheet for this month.', 'danger')
            return redirect(url_for('employee_timesheets'))
        
        year, month = backfill_year, backfill_month
        edit_allowed = True  # Always allow editing for backfill
        current_month = datetime(year, month, 1).strftime('%B %Y')
    else:
        # Normal current month logic
        year, month = current_date.year, current_date.month
        current_month = current_date.strftime('%B %Y')
        
        if current_date.day < 1:
            flash("You can only fill timesheets after the 1st of the month.", 'fill_timesheet_warning')
            return redirect(url_for('employee_timesheets'))
        
        edit_allowed = current_date.day <= 30

    start_date = datetime(year, month, 1)
    end_date = (start_date.replace(day=28) + timedelta(days=4)).replace(day=1)
    
    # Get assigned projects
    assigned_projects = EmployeeProjectAssignment.query.filter_by(employee_id=current_user.id).all()
    if not assigned_projects:
        flash("No projects assigned. Please contact your manager.", 'fill_timesheet_warning')
        return redirect(url_for('dashboard'))

    # Build client → projects map
    client_project_map = defaultdict(list)
    for assignment in assigned_projects:
        project = assignment.project
        client = project.parent_client
        if client and client.is_active and project.is_active:
            client_project_map[client.name].append(project.name)

    # Get existing timesheets
    existing_timesheets = Timesheet.query.filter(
        Timesheet.employee_id == current_user.id,
        Timesheet.date >= start_date.date(),
        Timesheet.date < end_date.date()
    ).all()
    ts_map = {(ts.date, ts.client, ts.project): ts for ts in existing_timesheets}

    # Get leave info
    leave_info_by_date_and_client = {}
    approved_leaves = LeaveRequest.query.filter(
        LeaveRequest.employee_id == current_user.id,
        LeaveRequest.status == 'Approved',
        LeaveRequest.start_date <= end_date.date(),
        LeaveRequest.end_date >= start_date.date()
    ).all()
    for leave in approved_leaves:
        for i in range((leave.end_date - leave.start_date).days + 1):
            day = leave.start_date + timedelta(days=i)
            if day.month == month and day.year == year:
                leave_info_by_date_and_client[(day, leave.client)] = {
                    'hours': 4 if leave.leave_type == 'Half Day leave' else 0,
                    'remark': 'Half Day Leave' if leave.leave_type == 'Half Day leave' else 'Leave',
                    'editable_hours': False,
                    'editable_remarks': leave.leave_type == 'Half Day leave'
                }

    # Get holidays
    holidays = Holiday.query.filter(
        Holiday.date >= start_date.date(),
        Holiday.date < end_date.date()
    ).all()
    holiday_dates = {h.date for h in holidays}

    # Build timesheet data
    timesheet_data = []
    num_days = monthrange(year, month)[1]
    for day in range(1, num_days + 1):
        date_obj = datetime(year, month, day).date()
        for client, projects in client_project_map.items():
            for project in projects:
                key = (date_obj, client, project)
                ts = ts_map.get(key)

                hours = ''
                remark = ''
                read_only_hours = False
                read_only_remarks = False

                leave_data = leave_info_by_date_and_client.get((date_obj, client))
                if leave_data:
                    hours = leave_data['hours']
                    remark = leave_data['remark']
                    read_only_hours = not leave_data['editable_hours']
                    read_only_remarks = not leave_data['editable_remarks']
                elif ts:
                    hours = ts.hours_worked
                    remark = ts.remarks
                    read_only_hours = not ts.allow_editing
                    read_only_remarks = not ts.allow_editing
                elif date_obj in holiday_dates: 
                    hours = 0
                    remark = 'Holiday'
                elif date_obj.weekday() >= 5:
                    hours = 0
                    remark = 'Saturday' if date_obj.weekday() == 5 else 'Sunday'
                    read_only_hours = False
                    read_only_remarks = False

                timesheet_data.append({
                    'date': date_obj.strftime('%d-%m-%Y'),
                    'client': client,
                    'project': project,
                    'hours_worked': hours,
                    'remarks': remark,
                    'read_only_hours': read_only_hours,
                    'read_only_remarks': read_only_remarks
                })

    # POST: Save submitted timesheets
    if request.method == 'POST':
        try:
            dates = request.form.getlist('date')
            clients = request.form.getlist('client')
            projects = request.form.getlist('project')
            hours_worked = request.form.getlist('hours_worked')
            remarks = request.form.getlist('remarks')
            action = request.form.get('action')

            MAX_REMARK_LENGTH = 500
            for remark in remarks:
                if len(remark) > MAX_REMARK_LENGTH:
                    flash("Remarks must be less than 500 characters.", 'fill_timesheet_danger')
                    return redirect(url_for('fill_timesheet', 
                                          backfill_month=backfill_month, 
                                          backfill_year=backfill_year) if is_backfill else url_for('fill_timesheet'))

            for i in range(len(dates)):
                date_obj = datetime.strptime(dates[i], '%d-%m-%Y').date()
                client = clients[i]
                project = projects[i]
                remark = remarks[i].strip()
                try:
                    hours = float(hours_worked[i]) if hours_worked[i].strip() else 0
                except:
                    hours = 0

                ts = Timesheet.query.filter_by(
                    employee_id=current_user.id,
                    date=date_obj,
                    client=client,
                    project=project
                ).first()
                if ts:
                    if ts.allow_editing or is_backfill:  # Allow editing for backfill
                        ts.hours_worked = hours
                        ts.remarks = remark
                        ts.status = 'Draft' if action == 'save_draft' else 'Pending'
                        ts.allow_editing = (action == 'save_draft')
                        ts.is_draft = (action == 'save_draft')
                else:
                    new_ts = Timesheet(
                        employee_id=current_user.id,
                        date=date_obj,
                        client=client,
                        project=project,
                        hours_worked=hours,
                        remarks=remark,
                        status='Draft' if action == 'save_draft' else 'Pending',
                        allow_editing=(action == 'save_draft'),
                        is_draft=(action == 'save_draft')
                    )
                    db.session.add(new_ts)

            # If this is a backfill submission, deactivate the permission after successful submission
            if is_backfill and action == 'submit':
                permission = BackfillPermission.query.filter_by(
                    employee_id=current_user.id,
                    month=month,
                    year=year,
                    is_active=True
                ).first()
                if permission:
                    permission.is_active = False

            db.session.commit()
            
            flash_msg = f"Timesheet {'draft saved' if action == 'save_draft' else 'submitted'} for {current_month}."
            flash_category = 'fill_timesheet_success' if action == 'submit' else 'fill_timesheet_info'
            
            # Add backfill indication to flash message
            if is_backfill and action == 'submit':
                flash_msg += " (Backfill submission completed)"
            
            flash(flash_msg, flash_category)
            return redirect(url_for('employee_timesheets'))

        except Exception as e:
            db.session.rollback()
            print(f"[Timesheet Save Error] {e}")
            flash(f"An error occurred while saving your timesheet: {e}", 'fill_timesheet_danger')

    return render_template(
        'fill_timesheet.html',
        current_month=current_month,
        timesheet_data=timesheet_data,
        client_project_map=client_project_map,
        edit_allowed=edit_allowed,
        is_backfill=is_backfill,
        user=current_user
    )
@app.route('/view_timesheet/<string:month>', methods=['GET'])
@login_required
def view_timesheet(month):
    if current_user.role not in ['Employee', 'Manager']:
        abort(403)
        flash('Only employees can access this page.', 'danger')
        return redirect(url_for('index'))

    try:
        month_date = datetime.strptime(month, '%B %Y')
    except ValueError:
        flash("Invalid month format.", 'danger')
        return redirect(url_for('employee_timesheets'))

    start_date = month_date.replace(day=1)
    end_date = (start_date + timedelta(days=32)).replace(day=1) - timedelta(days=1)

    timesheets = Timesheet.query.filter(
        Timesheet.employee_id == current_user.id,
        Timesheet.date >= start_date.date(),
        Timesheet.date <= end_date.date()
    ).order_by(Timesheet.date).all()

    all_timesheets = []
    clients = set()
    projects_by_client = {}

    for ts in timesheets:
        client = (ts.client or "N/A").strip()
        project = (ts.project or "N/A").strip()
        clients.add(client)

        if client not in projects_by_client:
            projects_by_client[client] = set()
        projects_by_client[client].add(project)

        all_timesheets.append({
            'date': ts.date.strftime('%d-%m-%Y'),
            'client': client,
            'project': project,
            'hours_worked': ts.hours_worked or 0.0,
            'remarks': ts.remarks or ""
        })

    sorted_clients = sorted(clients)
    selected_client = sorted_clients[0] if sorted_clients else None

    return render_template(
        'view_timesheet.html',
        month=month,
        timesheets=all_timesheets,
        clients=sorted_clients,
        projects_by_client={k: sorted(v) for k, v in projects_by_client.items()},
        selected_client=selected_client,
        user=current_user
    )
@app.route('/manager_timesheets', methods=['GET'])
@login_required
def manager_timesheets():
    if current_user.role not in ['Manager', 'HR', 'R_Manager']:
        abort(403)
        flash('Only managers and HR can access this page.', 'danger')
        return redirect(url_for('index'))    
    search_query = request.args.get('search', '').strip().lower()
    if current_user.role == 'Manager':
        employee_query = Employee.query.filter(
            Employee.reporting_managers.any(Employee.id == current_user.id)
        )
    else:
        employee_query = Employee.query
    if search_query:
        employee_query = employee_query.filter(
            db.func.lower(Employee.name).ilike(f"{search_query}%")
        )  
    page = request.args.get('page', 1, type=int)
    per_page = 30
    pagination = employee_query.paginate(page=page, per_page=per_page, error_out=False)
    employees = pagination.items
    return render_template(
        'manager_timesheets.html',
        employees=employees,
        pagination=pagination,
        current_user=current_user,
        user= current_user,
        search_query=search_query
    )
@app.route('/view_employee_timesheets/<int:employee_id>', methods=['GET'])
@login_required
def view_employee_timesheets(employee_id):
    if current_user.role not in ['Manager', 'HR', 'R_Manager']:
        abort(403)
        flash('Access restricted to Managers and HR.', 'danger')
        return redirect(url_for('index'))
    current_date = datetime.now()
    employee = Employee.query.get(employee_id)
    if not employee:
        flash('Employee not found.', 'danger')
        return redirect(url_for('manager_timesheets'))

    if current_user.role == 'Manager' and current_user not in employee.reporting_managers:
        flash('Access restricted to the reporting manager of this employee.', 'danger')
        return redirect(url_for('manager_timesheets'))

    timesheets = Timesheet.query.filter_by(employee_id=employee_id, is_draft=False).order_by(Timesheet.date).all()
    current_clients = {
        assn.client.name.strip()
        for assn in EmployeeClientAssignment.query
                     .filter_by(employee_id=employee_id)
                     .join(Client)
                     .filter(Client.is_active == True)
                     .all()
    }

    current_projects = {
        assn.project.name.strip()
        for assn in EmployeeProjectAssignment.query
                     .filter_by(employee_id=employee_id)
                     .join(Project)
                     .filter(Project.is_active == True)
                     .all()
    }

    show_client_filter = len(current_clients) > 1
    show_project_filter = len(current_projects) > 1
    leave_requests = LeaveRequest.query.filter_by(employee_id=employee_id, status='Approved').order_by(LeaveRequest.start_date).all()

    timesheets_by_month = defaultdict(list)
    leaves_by_month = defaultdict(list)
    monthly_leave_summary = defaultdict(int)
    total_hours_by_month = defaultdict(int)
    statuses_by_month = defaultdict(set)

    missing_months_with_resubmit = []
   
    if current_user.role == 'HR':
        current_date = datetime.now()
    doj = employee.date_of_joining
 
    missing_months_with_resubmit = []
   
    if doj:
        doj_start = doj.replace(day=1)
 
        for i in range(1, 7):
            check_month = current_date - relativedelta(months=i)
            if check_month.replace(day=1).date() < doj_start:
                continue
 
            month_str = check_month.strftime('%B %Y')
            month_start = check_month.replace(day=1)
            month_end = (month_start + relativedelta(months=1)) - timedelta(days=1)
 
            month_timesheets = Timesheet.query.filter(
                Timesheet.employee_id == employee_id,
                Timesheet.date >= month_start,
                Timesheet.date <= month_end,
                Timesheet.is_draft == False
            ).count()
 
            if month_timesheets == 0:
                missing_months_with_resubmit.append({
                    'month_str': month_str,
                    'year': check_month.year,
                    'month_num': check_month.month
                })
    leave_info = {}
    for lr in leave_requests:
        month_str = lr.start_date.strftime('%B %Y')
        for i in range((lr.end_date - lr.start_date).days + 1):
            day = lr.start_date + timedelta(days=i)
            leave_info[(day, lr.client)] = lr.leave_type

            leaves_by_month[month_str].append({
                'date': day.strftime('%d-%m-%Y'),
                'leave_type': lr.leave_type,
                'client': lr.client if lr.client else 'N/A'
            })
            monthly_leave_summary[month_str] += 1

    for ts in timesheets:
        month_str = ts.date.strftime('%B %Y')
        date_obj = ts.date
        client = ts.client if ts.client else 'N/A'

        leave_key = (date_obj, client)
        if leave_key in leave_info:
            leave_type = leave_info[leave_key]
            if leave_type == 'Half Day leave':
                hours_worked = 4
                remarks = 'Half Day Leave'
            else:
                hours_worked = 0
                remarks = 'Leave'
        else:
            hours_worked = ts.hours_worked if ts.hours_worked is not None else 0
            remarks = ts.remarks if ts.remarks else ''

        timesheets_by_month[month_str].append({
            'formatted_date': date_obj.strftime('%d-%m-%Y'),
            'employee_id': employee.employee_id,
            'employee_name': employee.name,
            'client': client,
            'project': ts.project if ts.project else 'N/A',
            'hours_worked': hours_worked,
            'remarks': remarks
        })
        total_hours_by_month[month_str] += hours_worked
        statuses_by_month[month_str].add(ts.status)

    sorted_months = sorted(timesheets_by_month.keys(), key=lambda m: datetime.strptime(m, '%B %Y'), reverse=True)
    timesheet_data = timesheets_by_month

    finalized_hours_by_month = {
        (f.year, f.month): f.finalized_hours
        for f in FinalizedMonthlyHours.query.filter_by(employee_id=employee.id).all()
    }

    approved_hours_by_month = {
        month: finalized_hours_by_month.get((
            datetime.strptime(month, '%B %Y').year,
            datetime.strptime(month, '%B %Y').month
        ), None)
        for month in sorted_months
    }

    return render_template(
        'view_employee_timesheets.html',
        employee=employee,
        timesheets_by_month=timesheets_by_month,
        total_hours_by_month=total_hours_by_month,
        approved_hours_by_month=approved_hours_by_month,
        sorted_months=sorted_months,
        leaves_by_month=leaves_by_month,
        user=current_user,
        monthly_leave_summary=monthly_leave_summary,
        timesheet_data=timesheet_data,
        show_client_filter=show_client_filter,
        show_project_filter=show_project_filter,
        current_clients=sorted(current_clients),
        current_projects=sorted(current_projects),
        missing_months_with_resubmit=missing_months_with_resubmit,
        statuses_by_month=statuses_by_month
    )
@app.route('/enable_resubmission', methods=['POST'])
@login_required
def enable_resubmission():
    if current_user.role != 'HR':
        abort(403)
        flash('Only HR can enable resubmission.', 'danger')
        return redirect(url_for('index'))
    
    employee_id = request.form.get('employee_id')
    month = int(request.form.get('month'))
    year = int(request.form.get('year'))
    
    # Create backfill permission
    permission = BackfillPermission(
        employee_id=employee_id,
        month=month,
        year=year,
        enabled_by=current_user.id,
        enabled_at=datetime.now(),
        is_active=True
    )
    db.session.add(permission)
    db.session.commit()
    
    employee = Employee.query.get(employee_id)
    month_str = datetime(year, month, 1).strftime('%B %Y')
    
    flash(f'Resubmission enabled for {employee.name} for {month_str}', 'success')
    return redirect(url_for('view_employee_timesheets', employee_id=employee_id))

@app.route('/download_timesheet/<int:employee_id>/<month>', methods=['GET'])
@login_required
def download_timesheet(employee_id, month):
    import calendar
    if current_user.role not in ['Manager', 'HR', 'R_Manager']:
        abort(403)
        flash('Access restricted to Managers and HR.', 'danger')
        return redirect(url_for('index'))
    employee = Employee.query.get(employee_id)
    if not employee:
        flash('Employee not found.', 'danger')
        return redirect(url_for('manager_timesheets'))
    try:
        dt = datetime.strptime(month, "%B %Y")
    except ValueError:
        flash('Invalid month format.', 'danger')
        return redirect(url_for('manager_timesheets'))
    year, month_num = dt.year, dt.month
    last_day = calendar.monthrange(year, month_num)[1]
    timesheets = Timesheet.query.filter(
        Timesheet.employee_id == employee_id,
        Timesheet.date >= datetime(year, month_num, 1),
        Timesheet.date <= datetime(year, month_num, last_day),
        Timesheet.is_draft == False
    ).order_by(Timesheet.date.asc()).all()
    timesheet_data = []
    for ts in timesheets:
        timesheet_data.append({
            'Date': ts.date.strftime('%d-%m-%Y'),
            'Employee ID': employee.employee_id,
            'Employee Name': employee.name,
            'Client': ts.client or '',
            'Project': ts.project or '',
            'Hours Worked': int(ts.hours_worked) if ts.hours_worked else 0,
            'Remarks': ts.remarks or '',
        })
    df = pd.DataFrame(timesheet_data)
    filename = f'timesheet_{employee.employee_id}_{month.replace(" ", "_")}.xlsx'
    df.to_excel(filename, index=False)
    return send_file(filename, as_attachment=True)
@app.route('/approve_timesheets/<int:employee_id>/<string:month>', methods=['POST'])
@login_required
def approve_timesheets(employee_id, month):
    if current_user.role not in ['Manager', 'HR', 'R_Manager']:
        abort(403)
        flash('Access restricted to Managers and HR.', 'approve_timesheets_danger')
        return redirect(url_for('dashboard'))
    try:
        month_date = datetime.strptime(month, '%B %Y')
    except ValueError:
        flash("Invalid month format. Use 'Month Year' format (e.g., 'December 2024').", 'approve_timesheets_danger')
        return redirect(url_for('pending_timesheets'))
    
    timesheets = Timesheet.query.filter(
        Timesheet.employee_id == employee_id,
        Timesheet.status == 'Pending',
        Timesheet.date.between(
            month_date.replace(day=1),
            (month_date.replace(day=1) + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        )
    ).all()

    if not timesheets:
        flash('No pending timesheets found for the selected employee and month.', 'approve_timesheets_danger')
        return redirect(url_for('pending_timesheets'))
    
    for timesheet in timesheets:
        timesheet.status = 'Approved'
        timesheet.manager_remarks = request.form.get('manager_remarks', '')

    try:
        db.session.commit()
        flash(f'Timesheets for {month} approved successfully.', 'approve_timesheets_success')
        # Send email notification using the existing template
        employee = Employee.query.get(employee_id)
        if employee and employee.email:
            subject = f"Timesheet Approved for {month}"
            context = {
                'employee': employee,
                'month': month,
                'timesheets': timesheets,
                'timesheet': timesheets[0] if timesheets else None
            }
            try:
                send_email(
                    to=employee.email,
                    subject=subject,
                    template='emails/timesheet_approval_notification.html',
                    **context
                )
                print(f"Attempted to send approval email to {employee.email} with subject: '{subject}'")
            except Exception as email_error:
                print(f"Error sending approval email: {email_error}")
    except Exception as e:
        print(e)
        db.session.rollback()
        flash(f'Error approving timesheets: {e}', 'approve_timesheets_danger')
    
    return redirect(url_for('pending_timesheets'))
@app.route('/reject_timesheets/<int:employee_id>/<string:month>', methods=['POST'])
@login_required
def reject_timesheets(employee_id, month):
    if current_user.role not in ['Manager', 'HR', 'R_Manager']:
        abort(403)
        flash('Only managers can perform this action.', 'reject_timesheets_danger')
        return redirect(url_for('pending_timesheets'))
    try:
        month_date = datetime.strptime(month, '%B %Y')
        start_date = month_date.replace(day=1)
        end_date = (start_date + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        timesheets = Timesheet.query.filter(
            Timesheet.employee_id == employee_id,
            Timesheet.date >= start_date,
            Timesheet.date <= end_date,
            Timesheet.status == 'Pending'
        ).all()
        if not timesheets:
            flash('No pending timesheets found for the selected month.', 'reject_timesheets_danger')
            return redirect(url_for('pending_timesheets'))
        
        manager_remarks = request.form.get('manager_remarks', '').strip()
        if not manager_remarks:
            flash('Please provide a reason for rejecting the timesheets.', 'reject_timesheets_danger')
            return redirect(url_for('pending_timesheets'))
        
        for timesheet in timesheets:
            timesheet.status = 'Rejected'
            timesheet.manager_remarks = manager_remarks
            timesheet.allow_editing = True
        
        db.session.commit()
        flash(f"Timesheets for {month} rejected successfully with reason: {manager_remarks}.", 'reject_timesheets_success')

        employee = Employee.query.get(employee_id)
        if employee and employee.email:
            subject = f"Timesheet Rejected for {month}"
            context = {
                'employee': employee,
                'month': month,
                'manager_remarks': manager_remarks,
                'timesheets': timesheets,
                'timesheet': timesheets[0] if timesheets else None
            }            
            try:
                send_email(
                    to=employee.email,
                    subject=subject,
                    template='emails/timesheet_rejection.html',
                    **context
                )
                print(f"Attempted to send rejection email to {employee.email} with subject: '{subject}'")
            except Exception as email_error:
                print(f"Error sending rejection email: {email_error}")
        else:
            print("Employee record not found or missing email address.")
    except Exception as e:
        print(f"Error in reject_timesheets endpoint: {e}")
        db.session.rollback()
        flash(f"Error rejecting timesheets: {e}", 'reject_timesheets_danger')

    return redirect(url_for('pending_timesheets'))
@app.route('/reject_approved_timesheets/<int:employee_id>/<string:month>', methods=['POST'])
@login_required
def reject_approved_timesheets(employee_id, month):
    if current_user.role not in ['Manager', 'HR', 'R_Manager']:
        abort(403)
        flash('Only managers can perform this action.', 'reject_timesheets_danger')
        return redirect(url_for('pending_timesheets'))
    
    try:
        month_date = datetime.strptime(month, '%B %Y')
        start_date = month_date.replace(day=1)
        end_date = (start_date + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        
        timesheets = Timesheet.query.filter(
            Timesheet.employee_id == employee_id,
            Timesheet.date >= start_date,
            Timesheet.date <= end_date,
            Timesheet.status == 'Approved'
        ).all()
        
        if not timesheets:
            flash('No approved timesheets found for the selected month.', 'reject_timesheets_danger')
            return redirect(url_for('pending_timesheets'))
        
        manager_remarks = request.form.get('manager_remarks', '').strip()
        if not manager_remarks:
            flash('Please provide a reason for rejecting the approved timesheets.', 'reject_timesheets_danger')
            return redirect(url_for('pending_timesheets'))

        for timesheet in timesheets:
            timesheet.status = 'Rejected'
            timesheet.manager_remarks = manager_remarks
            timesheet.allow_editing = True
        
        db.session.commit()
        flash(f"Approved timesheets for {month} have been rejected with reason: {manager_remarks}.", 'reject_timesheets_success')

        employee = Employee.query.get(employee_id)
        if employee and employee.email:
            subject = f"Previously Approved Timesheet Rejected for {month}"
            context = {
                'employee': employee,
                'month': month,
                'manager_remarks': manager_remarks,
                'timesheets': timesheets,
                'timesheet': timesheets[0] if timesheets else None,
                'was_previously_approved': True
            }            
            try:
                send_email(
                    to=employee.email,
                    subject=subject,
                    template='emails/timesheet_rejection.html',
                    **context
                )
                print(f"Attempted to send rejection email to {employee.email} with subject: '{subject}'")
            except Exception as email_error:
                print(f"Error sending rejection email: {email_error}")
        
    except Exception as e:
        print(f"Error in reject_approved_timesheets endpoint: {e}")
        db.session.rollback()
        flash(f"Error rejecting approved timesheets: {e}", 'reject_timesheets_danger')

    return redirect(url_for('pending_timesheets'))

@app.route('/pending_timesheets', methods=['GET'])
@login_required
def pending_timesheets():
    if current_user.role not in ['Manager', 'HR', 'R_Manager']:
        abort(403)
        flash('Access restricted to Managers and HR.', 'pending_ts_danger')
        return redirect(url_for('dashboard'))

    if current_user.role == 'Manager':
        active_employees = Employee.query.filter(
            Employee.reporting_managers.any(Employee.id == current_user.id),
            Employee.active == True
        ).all()
        deactivated_employees = Employee.query.filter(
            Employee.reporting_managers.any(Employee.id == current_user.id),
            Employee.active == False
        ).all()
    else:
        active_employees = Employee.query.filter(Employee.active == True).all()
        deactivated_employees = Employee.query.filter(Employee.active == False).all()

    all_employees = []
    IST = pytz.timezone('Asia/Kolkata')
    current_date = datetime.now(IST)
    start_current = datetime(current_date.year, current_date.month, 1)
    end_current = (start_current.replace(day=28) + timedelta(days=4)).replace(day=1)

    for emp in active_employees:
        emp.is_deactivated = False
        all_employees.append(emp)

    for emp in deactivated_employees:
        has_ts = Timesheet.query.filter(
            Timesheet.employee_id == emp.id,
            Timesheet.date >= start_current,
            Timesheet.date < end_current
        ).first()
        if has_ts:
            emp.is_deactivated = True
            all_employees.append(emp)

    if not all_employees:
        flash('No employees found in the system.', 'pending_ts_warning')
        return render_template('pending_timesheets.html', employees_needing_timesheets=[], employees_with_submissions=[])

    all_employee_ids = [e.id for e in all_employees]
    
    flag_path = FLAG_DIR / f"auto_approved_{current_date:%Y_%m}.flag"
    if flag_path.exists() and not session.get("auto_notice_seen"):
        flash("All pending non-draft timesheets for this month were auto-approved on the 5th.", "info")
        session["auto_notice_seen"] = True

    holidays = Holiday.query.filter(
        Holiday.date >= start_current.date(),
        Holiday.date < end_current.date()
    ).all()
    holiday_dates = {h.date for h in holidays}

    all_leaves = LeaveRequest.query.filter(
        LeaveRequest.employee_id.in_(all_employee_ids),
        LeaveRequest.status == 'Approved',
        LeaveRequest.start_date <= end_current.date(),
        LeaveRequest.end_date >= start_current.date()
    ).all()

    leave_dates_by_employee = defaultdict(set)
    for leave in all_leaves:
        days = (leave.end_date - leave.start_date).days + 1
        for i in range(days):
            day = leave.start_date + timedelta(days=i)
            if start_current.date() <= day < end_current.date():
                leave_dates_by_employee[leave.employee_id].add(day)

    employees_with_submissions = []
    employees_needing_timesheets = []
    num_days = monthrange(current_date.year, current_date.month)[1]

    for employee in all_employees:

        submitted_days = Timesheet.query.filter(
            Timesheet.employee_id == employee.id,
            Timesheet.date >= start_current,
            Timesheet.date < end_current,
            Timesheet.is_draft == False,
            Timesheet.status.in_(['Pending', 'Approved', 'Rejected'])
        ).with_entities(Timesheet.date, Timesheet.status).all()

        submitted_dates = {ts.date for ts in submitted_days}

        required_dates = set()
        for day in range(1, num_days + 1):
            date_obj = datetime(current_date.year, current_date.month, day).date()

            if date_obj.weekday() >= 5:
                continue

            if date_obj in holiday_dates:
                continue

            if date_obj in leave_dates_by_employee.get(employee.id, set()):
                continue

            required_dates.add(date_obj)

        if required_dates.issubset(submitted_dates):
            all_ts = Timesheet.query.filter(
                Timesheet.employee_id == employee.id,
                Timesheet.date >= start_current,
                Timesheet.date < end_current,
                Timesheet.is_draft == False,
                Timesheet.status.in_(['Pending', 'Approved', 'Rejected']),
                Timesheet.remarks != 'Leave'
            ).order_by(Timesheet.last_modified.desc()).all()
            
            if all_ts:
                statuses = {ts.status for ts in all_ts}
                latest_ts = all_ts[0]
                
                employees_with_submissions.append({
                    'employee': employee,
                    'last_submission_date': latest_ts.last_modified,
                    'statuses': statuses,
                    'manager_remarks': latest_ts.manager_remarks if latest_ts.status == 'Rejected' else None,
                    'has_pending': 'Pending' in statuses,
                    'has_approved': 'Approved' in statuses,
                    'month': current_date.strftime('%B %Y')
                })
        else:
            employees_needing_timesheets.append(employee)
    employees_with_submissions.sort(key=lambda x: x['last_submission_date'] or datetime.min, reverse=True)
    messages = get_flashed_messages(with_categories=True)

    return render_template(
        'pending_timesheets.html',
        employees_needing_timesheets=employees_needing_timesheets,
        employees_with_submissions=employees_with_submissions,
        user=current_user,
        messages=messages
    )
@app.route('/toggle_timesheet_editing/<int:employee_id>/<string:month>', methods=['POST'])
@login_required
def toggle_timesheet_editing(employee_id, month):
    if current_user.role not in ['Manager', 'HR']:
        flash('Only managers can perform this action.', 'danger')
        return redirect(url_for('dashboard'))
    try:
        month_date = datetime.strptime(month, '%B %Y')
        start_date = month_date.replace(day=1)
        end_date = (start_date + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        timesheets = Timesheet.query.filter(
            Timesheet.employee_id == employee_id,
            Timesheet.date.between(start_date, end_date)
        ).all()
        if not timesheets:
            flash('No timesheets found for the selected month.', 'warning')
            return redirect(url_for('manager_timesheets'))
        for timesheet in timesheets:
            timesheet.allow_editing = not timesheet.allow_editing
        db.session.commit()
        status = 'enabled' if timesheets[0].allow_editing else 'disabled'
        flash(f'Timesheet editing has been {status} for {month}.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error toggling editing: {e}', 'danger')
    return redirect(url_for('view_employee_timesheets', employee_id=employee_id))
def fetch_dropdown_data():
    employees = Employee.query.filter_by(role='employee').all()
    clients = Client.query.filter_by(is_active=True).all()
    projects = Project.query.filter_by(is_active=True).join(Client).all()
    return employees, clients, projects
@app.route('/update_project_name', methods=['POST'])
@login_required
def update_project_name():
    if current_user.role not in ['Manager', 'HR']:
        abort(403)
 
    project_id = request.form.get('project_id')
    new_name = request.form.get('project_name', '').strip()
 
    if not new_name:
        flash('Project name cannot be empty.', 'danger')
        return redirect(url_for('manage_assignments'))
 
    project = Project.query.get(project_id)
    if not project:
        flash('Project not found.', 'danger')
        return redirect(url_for('manage_assignments'))
 
    project.name = new_name
    db.session.commit()
    flash('Project name updated successfully.', 'success')
    return redirect(url_for('manage_assignments'))
 
@app.route('/update_client_name', methods=['POST'])
@login_required
def update_client_name():
    if current_user.role not in ['Manager', 'HR']:
        abort(403)
 
    client_id = request.form.get('client_id')
    newclient_name = request.form.get('client_name', '').strip()
 
    if not newclient_name:
        flash('Project name cannot be empty.', 'danger')
        return redirect(url_for('manage_assignments'))
 
    client = Client.query.get(client_id)
    if not client:
        flash('Client not found.', 'danger')
        return redirect(url_for('manage_assignments'))
 
    client.name = newclient_name
    db.session.commit()
    flash('Client name updated successfully.', 'success')
    return redirect(url_for('manage_assignments'))
 
 
@app.route('/manage_assignments', methods=['GET', 'POST'])
@login_required
def manage_assignments():
    """Manage Assignments: Assign clients/projects to employees or managers."""
    if current_user.role not in ['Manager', 'HR']:
        abort(403)
        flash('Access restricted to managers and HR.', 'danger')
        return redirect(url_for('index'))
   
    if request.method == 'POST':
        action = request.form.get('action')
        user_id = request.form.get('user_id')
       
        if not user_id:
            flash('Please select an employee/manager.', 'error')
            return redirect(url_for('manage_assignments'))
           
        user = Employee.query.get(user_id)
        if not user:
            flash('Selected user not found.', 'error')
            return redirect(url_for('manage_assignments'))
       
        if action == 'assign_client':
            client_ids = request.form.getlist('client_ids[]')
            if not client_ids:
                flash('Please select at least one client.', 'error')
            else:
                assigned_count = 0
                for client_id in client_ids:
                    client = Client.query.get(client_id)
                    if client and client.is_active:  # Only assign active clients
                        existing_assignment = EmployeeClientAssignment.query.filter_by(
                            employee_id=user.id, client_id=client.id
                        ).first()
                        if not existing_assignment:
                            assignment = EmployeeClientAssignment(employee_id=user.id, client_id=client.id)
                            db.session.add(assignment)
                            assigned_count += 1
                db.session.commit()
                if assigned_count > 0:
                    flash(f"Assigned {user.name} to {assigned_count} client(s) successfully.", 'success')
                else:
                    flash("No new clients were assigned (they may already be assigned or inactive).", 'info')
       
        elif action == 'delete_client':
            client_ids = request.form.getlist('client_ids[]')
            if not client_ids:
                flash('Please select at least one client to remove.', 'error')
            else:
                deleted_count = 0
                for client_id in client_ids:
                    assignment = EmployeeClientAssignment.query.filter_by(
                        employee_id=user.id, client_id=client_id
                    ).first()
                    if assignment:
                        db.session.delete(assignment)
                        deleted_count += 1
                db.session.commit()
                if deleted_count > 0:
                    flash(f"Removed {deleted_count} client(s) from {user.name} successfully.", 'success')
                else:
                    flash("No client assignments were found to remove.", 'info')
       
        elif action == 'assign_project':
            project_ids = request.form.getlist('project_ids[]')
            if not project_ids:
                flash('Please select at least one project.', 'error')
            else:
                assigned_count = 0
                for project_id in project_ids:
                    project = Project.query.get(project_id)
                    if project and project.is_active:  # Only assign active projects
                        existing_assignment = EmployeeProjectAssignment.query.filter_by(
                            employee_id=user.id, project_id=project.id
                        ).first()
                        if not existing_assignment:
                            assignment = EmployeeProjectAssignment(employee_id=user.id, project_id=project.id)
                            db.session.add(assignment)
                            assigned_count += 1
                db.session.commit()
                if assigned_count > 0:
                    flash(f"Assigned {user.name} to {assigned_count} project(s) successfully.", 'success')
                else:
                    flash("No new projects were assigned (they may already be assigned or inactive).", 'info')
       
        elif action == 'delete_project':
            project_ids = request.form.getlist('project_ids[]')
            if not project_ids:
                flash('Please select at least one project to remove.', 'error')
            else:
                deleted_count = 0
                for project_id in project_ids:
                    assignment = EmployeeProjectAssignment.query.filter_by(
                        employee_id=user.id, project_id=project_id
                    ).first()
                    if assignment:
                        db.session.delete(assignment)
                        deleted_count += 1
                db.session.commit()
                if deleted_count > 0:
                    flash(f"Removed {deleted_count} project(s) from {user.name} successfully.", 'success')
                else:
                    flash("No project assignments were found to remove.", 'info')
   
    # Get active users, clients, and projects
    users = Employee.query.filter(
        Employee.role.in_(['Employee', 'Manager']),
        Employee.active == True
    ).all()
   
    clients = Client.query.filter_by(is_active=True).all()
    projects = Project.query.filter_by(is_active=True).all()
 
    return render_template('manage_assignments.html',
                         users=users,
                         clients=clients,
                         projects=projects,
                         user=current_user)
def filter_active_assignments(assignments):
    if not assignments:
        return []
    return [
        assignment for assignment in assignments
        if assignment.employee and assignment.employee.active
    ]
@app.route('/assignments-dashboard', methods=['GET'])
def assignments_dashboard():
    clients = Client.query.options(
        joinedload(Client.projects)
            .joinedload(Project.employee_assignments)
            .joinedload(EmployeeProjectAssignment.employee)
    ).filter_by(is_active=True).all()

    for client in clients:
        for project in client.projects:
            project.employee_assignments = filter_active_assignments(project.employee_assignments)

    return render_template('assignments_dashboard.html', clients=clients, user=current_user)

@app.route('/employee-client-assignments', methods=['GET'])
@login_required
def employee_client_assignments():
    if current_user.role not in ['HR', 'R_Manager']:
        abort(403)

    employees_data = []
    employees = Employee.query.filter_by(active=True).all()
    
    for employee in employees:
        client_names = []
        for assignment in employee.client_assignments:
            if employee.is_active:
                client_names.append(assignment.client.name)
        
        reporting_managers = []
        if employee.reporting_managers:
            reporting_managers = [mgr.name for mgr in employee.reporting_managers]
        elif employee.reporting_manager:
            reporting_managers = [employee.reporting_manager.name]
        
        employees_data.append({
            'name': employee.name,
            'employee_id': employee.employee_id,
            'clients': client_names if client_names else ['No client assigned'],
            'skills': employee.skills or 'Not specified',
            'reporting_managers': reporting_managers if reporting_managers else ['No manager assigned']
        })
    
    return render_template('employee_client_assignments.html', 
                           employees_data=employees_data, 
                           user=current_user)

@app.route('/manage-clients', methods=['GET', 'POST'])
@login_required
def manage_clients():
    if current_user.role not in ['Manager', 'HR', 'R_Manager']:
        abort(403)
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add_client':
            client_name = request.form.get('client_name')
            if not client_name:
                flash('Client name is required.', 'error')
                return redirect(url_for('manage_clients'))
            existing_client = Client.query.filter_by(name=client_name).first()
            if existing_client:
                flash('Client already exists.', 'info')
                return redirect(url_for('manage_clients'))

            new_client = Client(name=client_name)
            db.session.add(new_client)
            db.session.commit()
            flash(f"Client '{client_name}' added successfully.", 'success')

        elif action == 'add_projects_to_client':
            client_id = request.form.get('client_id')
            project_names = request.form.getlist('project_name[]') 
            
            if not client_id or not project_names:
                flash('Both client and project names are required.', 'error')
                return redirect(url_for('manage_clients'))
            
            client = Client.query.get(client_id)
            if not client:
                flash('Invalid client selected.', 'error')
                return redirect(url_for('manage_clients'))
            
            for project_name in project_names:
                if project_name.strip():  
                    existing_project = Project.query.filter_by(name=project_name.strip(), client_id=client.id).first()
                    if not existing_project:
                        new_project = Project(name=project_name.strip(), client_id=client.id)
                        db.session.add(new_project)
            
            db.session.commit()
            flash(f"Projects added to client '{client.name}' successfully.", 'success')

        return redirect(url_for('manage_clients'))
    clients = Client.query.all()
    return render_template('manage_clients.html', clients=clients, user=current_user)
@app.route('/change_assignments', methods=['GET', 'POST'])
@login_required
def change_assignments():
    """Page for modifying, deleting, and reassigning clients/projects."""
    if current_user.role not in ['Manager', 'HR']:
        abort(403)
        flash('Access restricted to managers and HR.', 'danger')
        return redirect(url_for('index'))
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'update_assignment':
            user_id = request.form.get('user_id')
            client_ids = request.form.getlist('client_ids[]')
            project_ids = request.form.getlist('project_ids[]')
            user = Employee.query.get(user_id)
            if user:
                EmployeeClientAssignment.query.filter_by(employee_id=user.id).delete()
                for client_id in client_ids:
                    client = Client.query.get(client_id)
                    if client:
                        new_assignment = EmployeeClientAssignment(employee_id=user.id, client_id=client.id)
                        db.session.add(new_assignment)
                EmployeeProjectAssignment.query.filter_by(employee_id=user.id).delete()
                for project_id in project_ids:
                    project = Project.query.get(project_id)
                    if project:
                        new_assignment = EmployeeProjectAssignment(employee_id=user.id, project_id=project.id)
                        db.session.add(new_assignment)
                db.session.commit()
                flash(f"Updated assignments for {user.name} successfully.", 'success')
        elif action == 'delete_project':
            project_id = request.form.get('project_id')
            project = Project.query.get(project_id)
            if project:
                db.session.delete(project)
                db.session.commit()
                flash(f"Deleted project '{project.name}' successfully.", 'success')
        elif action == 'delete_client':
            client_id = request.form.get('client_id')
            client = Client.query.get(client_id)
            if client:
                db.session.delete(client)
                db.session.commit()
                flash(f"Deleted client '{client.name}' successfully.", 'success')
    users = Employee.query.filter(Employee.role.in_(['Employee', 'Manager'])).all()
    clients = Client.query.filter_by(is_active=True).all()
    projects = Project.query.filter_by(is_active=True).all()

    return render_template('change_assignments.html', users=users, clients=clients, projects=projects, user= current_user)
@app.route('/manage_holidays', methods=['GET', 'POST'])
@login_required
def manage_holidays():
    if current_user.role != 'HR':
        abort(403)
        flash('Access restricted to HR.', 'danger')
        return redirect(url_for('index'))

    if request.method == 'POST':
        holiday_name = request.form.get('name')
        holiday_date = request.form.get('date')

        if not holiday_name or not holiday_date:
            flash('Both name and date are required.', 'danger')
            return redirect(url_for('manage_holidays'))

        holiday_date = datetime.strptime(holiday_date, '%Y-%m-%d').date()
        existing_holiday = Holiday.query.filter_by(date=holiday_date).first()
        if existing_holiday:
            flash(f"Holiday on {holiday_date} already exists: {existing_holiday.name}.", 'danger')
            return redirect(url_for('manage_holidays'))

        new_holiday = Holiday(name=holiday_name, date=holiday_date)
        try:
            db.session.add(new_holiday)
            db.session.commit()
            timesheets = Timesheet.query.filter_by(date=holiday_date).all()
            for timesheet in timesheets:
                if timesheet.allow_editing:  
                    timesheet.hours_worked = 0
                    timesheet.remarks = "Holiday"
            db.session.commit()

            flash(f"Holiday '{holiday_name}' added successfully and timesheets updated!", 'success')
        except Exception as e:
            db.session.rollback()
            flash(f"Error adding holiday: {e}", 'danger')

    holidays = Holiday.query.order_by(Holiday.date).all()
    holidays_by_year = defaultdict(list)
    for h in holidays:
        holidays_by_year[h.date.year].append(h)
    years = sorted(holidays_by_year.keys(), reverse=True)

    return render_template('manage_holidays.html',
                           holidays=holidays,
                           holidays_by_year=holidays_by_year,
                           years=years,
                           user=current_user)
@app.route('/delete_holiday/<int:holiday_id>', methods=['POST'])
@login_required
def delete_holiday(holiday_id):
    if current_user.role != 'HR':
        flash('Access restricted to HR.', 'danger')
        return redirect(url_for('index'))

    holiday = Holiday.query.get(holiday_id)
    if not holiday:
        flash('Holiday not found.', 'danger')
        return redirect(url_for('manage_holidays'))

    holiday_date = holiday.date
    try:
        db.session.delete(holiday)
        db.session.commit()
        timesheets = Timesheet.query.filter_by(date=holiday_date).all()
        for timesheet in timesheets:
            if timesheet.remarks == "Holiday":  
                timesheet.remarks = ""
                timesheet.hours_worked = None 
        db.session.commit()

        flash(f"Holiday '{holiday.name}' deleted successfully and timesheets updated!", 'success')
    except Exception as e:
        db.session.rollback()
        flash(f"Error deleting holiday: {e}", 'danger')

    return redirect(url_for('manage_holidays'))
@app.route('/set_approved_hours', methods=['GET', 'POST'])
@login_required
def set_approved_hours():
    if current_user.role == ['R_Manager','HR']:
        abort(403)
    month_str = request.args.get('month', datetime.now().strftime('%Y-%m'))
    try:
        month_date = datetime.strptime(month_str, '%Y-%m')
    except ValueError:
        flash("Invalid month format.", "danger")
        return redirect(url_for('set_approved_hours'))

    year, month = month_date.year, month_date.month
    filter_mode = request.args.get('filter', 'all')
    current_month = datetime.now().strftime('%B %Y')
    employees = Employee.query.filter(Employee.active == True).all()
    finalized_map = {
        (f.employee_id): f.finalized_hours
        for f in FinalizedMonthlyHours.query.filter_by(year=year, month=month).all()
    }
    start_date = datetime(year, month, 1)
    end_date = (start_date.replace(day=28) + timedelta(days=4)).replace(day=1)
    total_map = {}

    for emp in employees:
        timesheets = Timesheet.query.filter_by(employee_id=emp.id, is_draft=False)\
                        .filter(Timesheet.date >= start_date, Timesheet.date < end_date).all()

        total_hours = sum(ts.hours_worked or 0 for ts in timesheets if ts.remarks not in ['Leave', 'Holiday', 'Saturday', 'Sunday'])
        total_map[emp.id] = total_hours

    manual_ids = {
        f.employee_id for f in FinalizedMonthlyHours.query.filter_by(year=year, month=month, manually_updated=True)
    }
    auto_ids = {
        f.employee_id for f in FinalizedMonthlyHours.query.filter_by(year=year, month=month, manually_updated=False)
    }

    if filter_mode == 'manual':
        employees = [e for e in employees if e.id in manual_ids]
    elif filter_mode == 'auto':
        employees = [e for e in employees if e.id in auto_ids]


    if request.method == 'POST':
        for emp in employees:
            key = f"finalized_{emp.id}"
            if key in request.form and request.form[key].strip() != '':
                try:
                    hours = float(request.form[key])
                    is_manual = True
                except ValueError:
                    flash(f"Invalid hours value for {emp.name}", "warning")
                    continue
            else:
                hours = total_map.get(emp.id, 0)
                is_manual = False

            existing = FinalizedMonthlyHours.query.filter_by(employee_id=emp.id, year=year, month=month).first()
            if existing:
                existing.finalized_hours = hours
                existing.manually_updated = is_manual
            else:
                db.session.add(FinalizedMonthlyHours(
                    employee_id=emp.id,
                    year=year,
                    month=month,
                    finalized_hours=hours,
                    manually_updated=is_manual
                ))
        db.session.commit()
        flash("Finalized hours updated successfully.", "success")
        return redirect(url_for('set_approved_hours', month=month_str, filter=filter_mode))

    return render_template(
        'set_approved_hours.html',
        employees=employees,
        user=current_user,
        month_str=month_str,
        year=year,
        month=month,
        current_month=current_month,
        month_date=month_date,
        calculated_hours=total_map,
        finalized_hours=finalized_map,
        filter_mode=filter_mode
    )

scheduler.add_job(
    _auto_approve_timesheets,
    trigger="cron",
    id="auto_approve_timesheets",
    day=5,
    hour=0,
    minute=10,
    timezone=timezone('Asia/Kolkata'),
    replace_existing=True,
)

@app.route('/api/token', methods=['POST'])
def get_token():
    data = request.json
    api_key = data.get('api_key')

    if api_key != 'YOUR_SECRET_API_KEY':
        return jsonify({"msg": "Invalid API Key"}), 401

    access_token = create_access_token(identity='external_client')
    return jsonify(access_token=access_token)


@app.route('/api/clients_and_projects', methods=['GET'])
@jwt_required()
def clients_and_projects():
    active_clients = Client.query.filter_by(is_active=True).all()

    payload = {"clients": []}
    for client in active_clients:
        active_projects = [project for project in client.projects if project.is_active]

        client_data = {
            "client_id": client.id,
            "client_name": client.name,
            "projects": []
        }

        for project in active_projects:
            client_data["projects"].append({
                "project_id": project.id,
                "project_name": project.name,
            })

        payload["clients"].append(client_data)

    return jsonify(payload)

@app.route('/api/timesheets_monthly_summary', methods=['GET'])
@jwt_required()
def timesheets_monthly_summary():
    year = request.args.get("year", type=int)
    month = request.args.get("month", type=int)

    if not (year and month):
        first = date.today().replace(day=1)
        prev = first - relativedelta(months=1)
        year, month = prev.year, prev.month

    first_day = date(year, month, 1)
    last_day = first_day + relativedelta(months=1) - timedelta(days=1)

    # Timesheet hours grouped
    ts_data = db.session.query(
        Timesheet.employee_id,
        Timesheet.client,
        Timesheet.project,
        func.sum(func.coalesce(Timesheet.hours_worked, 0)).label("total_hours")
    ).filter(
        Timesheet.is_draft.is_(False),
        Timesheet.date.between(first_day, last_day)
    ).group_by(
        Timesheet.employee_id,
        Timesheet.client,
        Timesheet.project
    ).all()

    client_project_hours = defaultdict(lambda: defaultdict(lambda: {"total_hours": 0, "projects": defaultdict(float)}))
    for eid, client, project, hours in ts_data:
        client = client or "Unspecified Client"
        project = project or "Unspecified Project"
        client_project_hours[eid][client]["total_hours"] += float(hours)
        client_project_hours[eid][client]["projects"][project] += float(hours)

    # Finalized monthly hours
    finalized_hours_map = {
        f.employee_id: f.finalized_hours
        for f in FinalizedMonthlyHours.query.filter_by(year=year, month=month).all()
    }

    # Leave data
    leave_days_totals = defaultdict(float)
    leave_dates_map = defaultdict(list)
    leave_periods_map = defaultdict(list)
    DATE_FMT = "%d-%m-%Y"

    leave_reqs = LeaveRequest.query.filter(
        LeaveRequest.status == "Approved",
        or_(
            LeaveRequest.start_date.between(first_day, last_day),
            LeaveRequest.end_date.between(first_day, last_day),
            and_(
                LeaveRequest.start_date <= first_day,
                LeaveRequest.end_date >= last_day
            )
        )
    ).all()

    for lr in leave_reqs:
        start = max(lr.start_date, first_day)
        end = min(lr.end_date, last_day)
        leave_periods_map[lr.employee_id].append({
            "start_date": lr.start_date.strftime(DATE_FMT),
            "end_date": lr.end_date.strftime(DATE_FMT),
        })
        for i in range((end - start).days + 1):
            d = start + timedelta(days=i)
            fmt = d.strftime(DATE_FMT)
            if lr.leave_type == "Half Day leave":
                leave_days_totals[lr.employee_id] += 0.5
                leave_dates_map[lr.employee_id].append(f"{fmt} (½)")
            else:
                leave_days_totals[lr.employee_id] += 1
                leave_dates_map[lr.employee_id].append(fmt)

    # Fallback raw totals
    total_hours_sub = db.session.query(
        Timesheet.employee_id.label("eid"),
        func.sum(func.coalesce(Timesheet.hours_worked, 0)).label("total_hours")
    ).filter(
        Timesheet.is_draft.is_(False),
        Timesheet.date.between(first_day, last_day)
    ).group_by(Timesheet.employee_id).subquery()

    rows = db.session.query(
        Employee.id.label("eid"),
        Employee.employee_id.label("emp_code"),
        Employee.name,
        func.coalesce(total_hours_sub.c.total_hours, 0).label("raw_hours")
    ).outerjoin(total_hours_sub, total_hours_sub.c.eid == Employee.id).all()

    payload = {
        "year": year,
        "month": month,
        "employees": []
    }

    for r in rows:
        emp_clients = []
        single_client_project = (
            r.eid in client_project_hours and
            len(client_project_hours[r.eid]) == 1 and
            len(list(client_project_hours[r.eid].values())[0]["projects"]) == 1
        )
        emp_finalized = finalized_hours_map.get(r.eid)
        total_hours = emp_finalized if single_client_project and emp_finalized is not None else float(r.raw_hours)

        if r.eid in client_project_hours:
            for client_name, info in client_project_hours[r.eid].items():
                for project_name, actual_hours in info["projects"].items():
                    if emp_finalized is not None and single_client_project:
                        project_hours = float(emp_finalized)
                    else:
                        project_hours = actual_hours
                    emp_clients.append({
                        "name": client_name,
                        "project": {
                            "name": project_name,
                            "working_hours": project_hours
                        }
                    })

        payload["employees"].append({
            "employee_id": r.emp_code,
            "employee_name": r.name,
            "total_hours": total_hours,
            "clients": emp_clients,
            "leave_days": leave_days_totals.get(r.eid, 0.0),
            "leave_periods": leave_periods_map.get(r.eid, []),
            "leave_dates": leave_dates_map.get(r.eid, [])
        })

    return jsonify(payload)
@app.route('/api/timesheets_monthly_records', methods=['GET'])
@jwt_required()
def timesheets_monthly_records():
    year  = request.args.get("year",  type=int)
    month = request.args.get("month", type=int)

    if not (year and month):
        first_of_this_month = date.today().replace(day=1)
        prev_month_start    = first_of_this_month - relativedelta(months=1)
        year, month         = prev_month_start.year, prev_month_start.month

    first_day = date(year, month, 1)
    last_day  = first_day + relativedelta(months=1) - timedelta(days=1)

    rows = (
        db.session.query(
            Timesheet.employee_id,
            Employee.employee_id.label("emp_code"),
            Employee.name.label("emp_name"),
            Timesheet.date,
            Timesheet.client,
            Timesheet.project,
            Timesheet.hours_worked,
            Timesheet.remarks,
        )
        .join(Employee, Employee.id == Timesheet.employee_id)
        .filter(
            Timesheet.is_draft.is_(False),
            Timesheet.date.between(first_day, last_day),
        )
        .order_by(Employee.employee_id.asc(), Timesheet.date.asc(), Timesheet.id.asc())
        .all()
    )
    payload = {
        "year":   year,
        "month":  month,
        "employees": []
    }

    emp_map = {}

    for r in rows:
        if r.employee_id not in emp_map:
            emp_block = {
                "employee_id":  r.emp_code,
                "employee_name": r.emp_name,
                "timesheets": []
            }
            emp_map[r.employee_id] = emp_block
            payload["employees"].append(emp_block)

        emp_map[r.employee_id]["timesheets"].append({
            "date":         r.date.strftime("%Y-%m-%d"),
            "client":       r.client   or "Unspecified Client",
            "project":      r.project  or "Unspecified Project",
            "hours_worked": r.hours_worked or 0.0,
            "remarks":      r.remarks  or ""
        })

    return jsonify(payload)
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=False)