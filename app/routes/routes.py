# Here we will create all routes that is required for Todo Flask app

# Import Libraries
from flask import Blueprint, render_template
from flask import redirect, request, url_for, flash, session
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from app import db, login_manager
from app.models.models import User, Task
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField,SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo


# Creating Blueprint

main = Blueprint('main', __name__)
# Login Route (User Loader)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# Creating Class for Register the User (Means Form)

class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(),Length(min=6)])
    confirm_password = PasswordField('Conform Password', validators=[DataRequired(),EqualTo('password') ])
    submit = SubmitField('Register')


# Creating Class for Login the User (Means Form)

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(),])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')



# Creating class for User tasks (Means Form)

class Taskform(FlaskForm):
    title = StringField('Task Title', validators=[DataRequired()])
    submit = SubmitField('Add Task')





# Route For Displaying Default Main Page

@main.route('/')
def index():
    return redirect(url_for('main.login'))

# Route For Displaying Register Page

@main.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit(): # It use POST by default
        hased_pw = generate_password_hash(form.password.data)
        new_user = User(username = form.username.data, email = form.email.data, password = hased_pw)
        db.session.add(new_user)
        db.session.commit()
        flash('Registration Successfull!!! Please Login Your Web app')
        return redirect(url_for('main.login'))
    return render_template('register.html', form = form)


# Route For Displaying Login Page

@main.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for('main.home'))
        else:
            flash('Invalid Credientials!!!')
    return render_template('login.html', form = form)

# Route For Displaying Logout Page
@main.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out Successfully!!!')
    return redirect(url_for('main.login'))

# Route For displying Home Page 

@main.route('/home', methods=['GET','POST'])
@login_required
def home():
    form = Taskform()
    if form.validate_on_submit():
        task = Task(title = form.title.data, user_id = current_user.id)
        db.session.add(task)
        db.session.commit()
        flash('Task Added Successfully!!!')
        return redirect(url_for('main.home'))
    tasks = Task.query.filter_by(user_id=current_user.id).order_by(Task.created_at.desc()).all()
    return render_template('home.html', form = form, tasks= tasks)

# Route for displaying Update page using task id and Its status

@main.route('/update/<int:task_id>/<string:status>')
@login_required
def update(task_id, status):
    task = Task.query.get_or_404(task_id)
    if task.owner != current_user:
        flash('You Cannot Update This Task!!!')
        return redirect(url_for('main.home'))
    task.status = status
    db.session.commit()
    flash('Task Updated Successfully!!!')
    return redirect(url_for('main.home'))





