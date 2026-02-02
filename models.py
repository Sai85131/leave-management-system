from app import *

employee_reporting_managers = db.Table('employee_reporting_managers',
    db.Column('employee_id', db.Integer, db.ForeignKey('employee.id'), primary_key=True),
    db.Column('manager_id', db.Integer, db.ForeignKey('employee.id'), primary_key=True)
)
class Employee(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.String(10), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=True)
    role = db.Column(db.String(50), nullable=False)
    designation = db.Column(db.String(100))
    date_of_joining = db.Column(db.Date)
    leaves_taken = db.Column(db.Integer, default=0)
    region= db.Column(db.String(255), nullable=True)
    reporting_manager_id = db.Column(db.Integer, db.ForeignKey('employee.id'))
    reporting_manager = db.relationship('Employee', remote_side=[id], backref='subordinates')
    reporting_managers = db.relationship('Employee',
        secondary=employee_reporting_managers,
        primaryjoin=(employee_reporting_managers.c.employee_id == id),
        secondaryjoin=(employee_reporting_managers.c.manager_id == id),
        backref='reportees'
    )
    signature_path = db.Column(db.String(255), nullable=True)
    active = db.Column(db.Boolean, default=True)
    assignments = db.relationship('EmployeeProjectAssignment', backref='employee')
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    def generate_reset_token(self):
        self.password_reset_token = str(uuid.uuid4())
        self.token_created_at = datetime.now(timezone.utc)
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
    reason = db.Column(db.String(255))
    status = db.Column(db.String(50), default='Pending')
    client = db.Column(db.String(100), nullable=True)
    rejection_reason = db.Column(db.String(255), nullable=True)
    manager_id = db.Column(db.Integer, nullable=True)

    employee = db.relationship('Employee', backref='leave_requests')

    def __repr__(self):
        return f'<LeaveRequest {self.id}>'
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
    project = db.Column(db.String(600), nullable=True)
    in_time = db.Column(db.Time, nullable=True)
    out_time = db.Column(db.Time, nullable=True)
    hours_worked = db.Column(db.Float, nullable=True)
    remarks = db.Column(db.String(500), nullable=True)
    submitted_date = db.Column(db.Date, default=datetime.now)
    status = db.Column(db.String(10), default='Pending')
    allow_editing = db.Column(db.Boolean, default=False)  
    manager_remarks = db.Column(db.String(1000))
    employee = db.relationship('Employee', backref='timesheets')
    is_draft = db.Column(db.Boolean, default=False)
    last_modified = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Timesheet {self.date} - {self.employee.name}>"
class Client(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    projects = db.relationship('Project', backref='parent_client', lazy=True, overlaps="client")
class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('client.id'))
    is_active = db.Column(db.Boolean, default=True)
    client = db.relationship('Client', back_populates='projects', overlaps="parent_client")
    employee_assignments = db.relationship('EmployeeProjectAssignment', backref='project')
class EmployeeProjectAssignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'))
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'))
class EmployeeClientAssignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('client.id'), nullable=False)
    # Relationships
    employee = db.relationship('Employee', backref='client_assignments')
    client = db.relationship('Client', backref='employee_assignments')
class Holiday(db.Model):
    __tablename__ = 'holidays'
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, unique=True)
    name = db.Column(db.String(100), nullable=False)