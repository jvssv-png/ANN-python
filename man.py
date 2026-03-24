from flask import Flask,request,redirect,url_for,render_template
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField,IntegerField,PasswordField
from wtforms.validators import InputRequired,Email,Length
from flask_bcrypt import Bcrypt
from flask_login import LoginManager,login_user,logout_user,current_user,UserMixin,login_required

app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///school.db'
app.config['SECRET_KEY']='shessh'
bcrypt=Bcrypt(app)
db=SQLAlchemy(app)
#login
login_manager=LoginManager(app)
login_manager.login_view='login'
class User(UserMixin,db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(20),unique=True,nullable=False)
    password=db.Column(db.String(20),unique=True,nullable=False)
class UserForm(FlaskForm):
    username=StringField('USERNAME',validators=[InputRequired(),Length(min=6,max=20)])
    password=StringField('PASSWORD',validators=[InputRequired(),Length(min=8,max=25)])  
class loginForm(FlaskForm):
    username=StringField('USERNAME',validators=[InputRequired(),Length(min=6,max=20)])
    password=StringField('PASSWORD',validators=[InputRequired(),Length(min=8,max=25)])   
class Student(db.Model):
    stud_id=db.Column(db.Integer,primary_key=True)
    stud_name=db.Column(db.String(20))
    stud_age=db.Column(db.Integer)
class StudentRegistrationForm(FlaskForm):
    student_name=StringField('MY NAME',validators=[InputRequired(),Length(min=5,max=10)])
    student_age=IntegerField('AGE',validators=[InputRequired()])

class Person(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(20))
    password=db.Column(db.String(200))
    email=db.Column(db.String(40))

with app.app_context():
    db.create_all()
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

#dashboard
@app.route('/dashboard')
@login_required
def dash():
    return render_template('dash.html')

#signup
@app.route('/signup',methods=['GET','POST'])
def signup():
    form=UserForm()
    if form.validate_on_submit():
        pwdhash=bcrypt.generate_password_hash(form.password.data)
        entry=User(username=form.username.data,password=pwdhash)
        db.session.add(entry)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('signup.html',form=form)

#login    
@app.route('/login',methods=['GET','POST'])
def login():
    form=loginForm()
    return render_template('login.html',form=form)
    
def index():
    details=Student.query.all()
    form=StudentRegistrationForm()
    if form.validate_on_submit():
        lname=form.student_name.data
        myage=form.student_age.data
        try:
            person=Student(stud_name=lname,stud_age=myage)
            db.session.add(person)
            db.session.commit()
            return redirect('/')
        except:
            print('Data not inserted')
    return render_template('index.html',form=form,details=details)
    #return 'Welcome to python'
@app.route('/about')
def aboutme():
    return 'About my life'
if __name__=='__main__':
    app.run(debug=True)