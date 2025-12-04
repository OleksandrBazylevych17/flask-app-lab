from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, Email


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[
        DataRequired(message="Це поле є обов'язковим")
    ])

    password = PasswordField("Password", validators=[
        DataRequired(message="Це поле є обов'язковим"),
        Length(min=4, max=10, message="Пароль повинен бути від 4 до 10 символів")
    ])

    remember = BooleanField("Remember me")

    submit = SubmitField("Sign in")