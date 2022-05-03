import os

from cs50 import SQL
from flask import Flask, flash, jsonify, redirect, render_template, request, session

# Configure application
app = Flask(__name__)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///birthdays.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":

        # TODO: Add the user's entry into the database

        # Get the data from the form filled by the user
        name = request.form.get("name")
        month = request.form.get("month")
        day = request.form.get("day")

        # Insert the data into the birthdays table
        # :name, :month and : day are the placeholders for the name, month and day
        # name, month and day are the actual values that will be inserted into the table
        db.execute("INSERT INTO birthdays (name, month, day) VALUES (:name, :month, :day)", name=name, month=month, day=day)

        # Redirect to the index page
        return redirect("/")

    else:

        # TODO: Display the entries in the database on index.html

        # Query the birthdays.db database for all birthdays.
        birthdays = db.execute("SELECT * FROM birthdays")

        # Pass all of that data to your index.html template.
        return render_template("index.html", birthdays=birthdays)

# Delete a birthday entry of database
@app.route("/delete", methods=["GET", "POST"])
def remove_name():
    # Remove name from database
    id = request.form.get("id")
    if id:
        db.execute("DELETE FROM birthdays WHERE id = :id", id=id)
    return redirect("/")

# Edit a birthday entry of database
@app.route("/edit", methods=["GET", "POST"])
def edit_name():
    # Edit name in DB
    id = request.form.get("id")
    if id:
        db.execute("UPDATE birthdays SET name = :name, month = :month, day = :day WHERE id = :id", name=request.form.get("name"), month=request.form.get("month"), day=request.form.get("day"), id=id)
    return redirect("/")