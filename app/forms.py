from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, Email, Regexp

class ContactForm(FlaskForm):
    name = StringField("Ім'я", validators=[
        DataRequired(message="Це поле обов'язкове"),
        Length(min=4, max=10, message="Ім'я має бути від 4 до 10 символів")
    ])
    
    email = StringField("Email", validators=[
        DataRequired(message="Це поле обов'язкове"),
        Email(message="Некоректний email")
    ])
    
    phone = StringField("Телефон", validators=[
        DataRequired(),
        Regexp(r'^\+380\d{9}$', message="Формат телефону має бути: +380XXXXXXXXX")
    ])
    
    subject = SelectField("Тема", choices=[
        ('general', 'Загальне питання'),
        ('collab', 'Співпраця'),
        ('bug', 'Повідомити про помилку')
    ])
    
    message = TextAreaField("Повідомлення", validators=[
        DataRequired(),
        Length(max=500, message="Повідомлення не може перевищувати 500 символів")
    ])
    
    submit = SubmitField("Відправити")
