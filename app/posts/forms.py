from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField, SelectField, SubmitField
from wtforms.fields import DateTimeLocalField
from wtforms.validators import DataRequired, Length, ValidationError
from app.posts.models import Post


class PostForm(FlaskForm):
    title = StringField('Title', validators=[
        DataRequired(message='Title is required'),
        Length(min=5, max=150, message='Title must be between 5 and 150 characters')
    ])
    
    content = TextAreaField('Content', validators=[
        DataRequired(message='Content is required'),
        Length(min=10, message='Content must be at least 10 characters')
    ])
    
    category = SelectField('Category', choices=[
        ('news', 'News'),
        ('publication', 'Publication'),
        ('tech', 'Tech'),
        ('other', 'Other')
    ], validators=[DataRequired()])
    
    publish_date = DateTimeLocalField('Publish Date', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    
    is_active = BooleanField('Active', default=True)
    
    submit = SubmitField('Save Post')
