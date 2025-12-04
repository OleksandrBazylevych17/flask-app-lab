from flask import render_template, redirect, url_for, flash, request
from app.forms import ContactForm 
import logging

logging.basicConfig(filename='form_data.log', level=logging.INFO, 
                    format='%(asctime)s - %(message)s')

def register_routes(app):
    @app.route("/")
    def resume():
        return render_template("resume.html", title="Резюме")

    @app.route("/contacts", methods=["GET", "POST"])
    def contacts():
        form = ContactForm()
        
        if form.validate_on_submit():
            try:
                logging.info(f"User: {form.name.data}, Email: {form.email.data}, Subject: {form.subject.data}")
                
                flash("Повідомлення успішно відправлено!", "success")
                
                return redirect(url_for('contacts'))
            except Exception as e:
                flash(f"Виникла помилка при відправці: {str(e)}", "danger")
        
        if form.errors:
            flash("Будь ласка, виправте помилки у формі", "danger")

        return render_template("contacts.html", title="Контакти", form=form)
