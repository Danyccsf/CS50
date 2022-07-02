# Flask-WTF
# Creating Form

# Import flask_wtf
from flask_wtf import Form
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, ValidationError
class RegisterForm(Form):
    username = StringField(label='username', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])
    submit = SubmitField('send')

