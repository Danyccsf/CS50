from functools import wraps
import sqlite3
import random
from ssl import AlertDescription
from django import db
from flask import Flask, session, render_template, request, g, redirect, url_for, flash

from click import option
from flask import send_file
from io import BytesIO

from registerform import RegisterForm


# Initialize a class for the database
app = Flask(__name__)   

# Define a secret key for encrypting cookies
app.secret_key = "sdasdw34wrfsdfsdfwe"      


# Register Form to the app
@app.route("/register", methods=["GET", "POST"])
def register():
    # Create a form instance and populate it with data from the request:
    registerform = RegisterForm()
    con = sqlite3.connect('cultures.db')
    cur = con.cursor()
    if request.method == "POST":
        # Get the data from the form and store it in the database
        if (request.form["username"]!="" and request.form["password"]!="" and request.form["password2"]!=""):
            username = request.form["username"]
            password = request.form["password"]
            password2 = request.form["password2"]

            # check if username already exists
            cur.execute("SELECT * FROM users WHERE username = ?", (username,))
            # if username already exists, return error message
            if cur.fetchone():
                session["error"] = "Username already exists!"
                return render_template("register.html", registerform=registerform, error=session["error"])
            # if username does not exist, add it to the database
            else:
                # If passwords do not match, return error message
                if password != password2:
                    session["error"] = "Passwords do not match!"
                    return render_template("register.html", registerform=registerform, error=session["error"])
                # If passwords match, add the user to the database
                else:
                    cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
                    con.commit()
                    con.close()
                    return redirect(url_for("login"))
        # if username or password is empty, return error message
        else:
            session["error"] = "Please fill in all fields!"
            return render_template("register.html", registerform=registerform, error=session["error"])
    # if request method is GET, return the register page
    else:
        return render_template("register.html", registerform=registerform)


# Login Form to the app
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # Get the username and password from the form
        username = request.form["username"]
        password = request.form["password"]

        con = sqlite3.connect('cultures.db')
        cur = con.cursor()
        # Check if the username and password are correct and return error message if not
        statement = f"SELECT * FROM users WHERE username='{username}' AND password='{password}';"
        cur.execute(statement)
        # if username and password are correct, return to the index page
        if not cur.fetchall():
            # User does not exist
            return render_template("login.html", error="User does not exist!")
        else:
            # User exists go to the index page
            
            # Store the username in the session
            session["username"] = username

            # Redirect to the index page
            return redirect(url_for("index"))

            
    else:
        # If the request method is GET, return the login page
        return render_template("login.html")
        

# Logout the user
@app.route("/logout")
def logout():
    # Remove the username from the session
    session.pop("username", None)
    # Redirect to the index page
    return render_template("index.html")



# Main route for the app
@app.route("/", methods=["GET", "POST"])
def index():
    # if user is not logged in, redirect to the index page
    if "username" not in session:
        
        return render_template("index.html")

    # if the user is logged in, return the index page
    else:
        username = session["username"]

        # Get the data from the database. Session lets us access the data across different routes
        session["all_cultures"], session["play_cultures"] = get_db() 

        # Render the index.html template with the data from the database
        return render_template("index.html", all_cultures=session["all_cultures"], 
                                            play_cultures=session["play_cultures"],
                                            username=username)


# Route for adding items to the database
@app.route("/add_cultures", methods=["POST"])
def add_cultures():    

    if "username" not in session:
        return redirect(url_for("login"))

    else:
        username = session["username"]
    
        # If selected item is already in the play list return the same page
        if request.form["select_cultures"] in session["play_cultures"]:

            # Show an error message in the html
            session["error"] = "Culture already in the culture list!"
            
            # Pass the data to the index route 
            return render_template("index.html", all_cultures=session["all_cultures"],
                                                play_cultures=session["play_cultures"],
                                                error=session["error"],
                                                username=username)

        # If play list number of items is less than 2:
        elif len(session["play_cultures"]) < 2:

            # Add the selected item to the play list and update the session
            session["play_cultures"].append(request.form["select_cultures"]) 
            
            # Update the session
            session.modified = True     
            
            # Return the user to the index page with the updated data
            return render_template("index.html", all_cultures=session["all_cultures"], 
                                            play_cultures=session["play_cultures"],
                                            username=username)

        else:
            # Show an error message in the html
            session["error"] = "There is already two cultures to compare!"

            # Pass the data to the index route 
            return render_template("index.html", all_cultures=session["all_cultures"],
                                                play_cultures=session["play_cultures"],
                                                error=session["error"],
                                                username=username)
    

# Route for removing items from the database
@app.route("/remove_cultures", methods=["POST"])
def remove_cultures():  

    if "username" not in session:
        return redirect(url_for("login"))
    else:
       username = session["username"]                                          
    
    # Select the active checkbox input elements from the html page and store them
    checked_boxes = request.form.getlist("check")

    # If the user has not selected any items to remove return the same page
    if len(checked_boxes) == 0:
            
        # Show an error message in the html
        session["error2"] = "You have not selected any items to remove!"

        # Pass the data to the index route
        return render_template("index.html", all_cultures=session["all_cultures"],
                                            play_cultures=session["play_cultures"],
                                            error2=session["error2"], username=username)

    # Loop through the checked boxes to remove them from the play list
    for item in checked_boxes: 
        
        # If the item is in the play list  
        if item in session["play_cultures"]:    
            
            # Find out the index of the item in the play list
            idx = session["play_cultures"].index(item) 
            
            # Popping (remove) it from the shopping list 
            session["play_cultures"].pop(idx)  
            
            # Update session
            session.modified = True

    # Return to the index page with the updated data
    return render_template("index.html", all_cultures=session["all_cultures"], 
                                        play_cultures=session["play_cultures"], 
                                        username=username)  

            
@app.route("/compare_cultures", methods=["POST"])
def compare_cultures():
    if "username" not in session:
        return redirect(url_for("login"))
    else:
        username = session["username"]

        # If the user has not selected two cultures to compare
        if len(session["play_cultures"]) != 2:

            # Show an error message in the html
            session["error2"] = "Please select two cultures to compare!"

            # Pass the data to the index route
            return render_template("index.html", all_cultures=session["all_cultures"],
                                                play_cultures=session["play_cultures"],
                                                error2=session["error2"], 
                                                username=username)
        else:
            # Get the names for play cultures selected
            culture1 = session["play_cultures"][0]
            culture2 = session["play_cultures"][1]

            # Get the data from the database
            db = getattr(g, '_database', None)

            # If the database is not connected:
            if db is None:
                # Connect to the database              
                db = g._database = sqlite3.connect('cultures.db')

            # Get the data from the database
            cursor = db.cursor()

            # Get the data from the database
            cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture1,))
            culture1_data = cursor.fetchone()   # fetchone() returns a tuple of one row of data
            
            # Get the data from the database
            cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture2,))
            culture2_data = cursor.fetchone()  

            # Close the database
            db.close()

            # Update the session
            session.modified = True 

            # Pass the data to the compare_cultures route
            return render_template("compare_cultures.html", culture1=culture1,
                                                        culture2=culture2,
                                                        culture1_data=culture1_data,
                                                        culture2_data=culture2_data,
                                                        username=username)

@app.route("/ceramics", methods=["POST"])
def ceramics():
    if "username" not in session:
        return redirect(url_for("login"))
    else:
        username = session["username"]

        # Get the names for play cultures selected
        culture1 = session["play_cultures"][0]
        culture2 = session["play_cultures"][1]

        # Get the data from the database
        db = getattr(g, '_database', None)

        # If the database is not connected:
        if db is None:
            # Connect to the database              
            db = g._database = sqlite3.connect('cultures.db')

        # Get the data from the database
        cursor = db.cursor()

        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture1,))
        culture1_data = cursor.fetchone()   
        
        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture2,))
        culture2_data = cursor.fetchone()  

        # Close the database
        db.close()

        # Update the session
        session.modified = True   

        # Pass the data to the compare_cultures route
        return render_template("ceramics.html", culture1=culture1,
                                                    culture2=culture2,
                                                    culture1_data=culture1_data,
                                                    culture2_data=culture2_data,
                                                    username=username)

@app.route("/metallurgy", methods=["POST"])
def metallurgy():
    if "username" not in session:
        return redirect(url_for("login"))
    else:
        username = session["username"]

        # Get the names for play cultures selected
        culture1 = session["play_cultures"][0]
        culture2 = session["play_cultures"][1]

        # Get the data from the database
        db = getattr(g, '_database', None)

        # If the database is not connected:
        if db is None:
            # Connect to the database              
            db = g._database = sqlite3.connect('cultures.db')

        # Get the data from the database
        cursor = db.cursor()

        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture1,))
        culture1_data = cursor.fetchone()   
        
        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture2,))
        culture2_data = cursor.fetchone()  

        # Close the database
        db.close()

        # Update the session
        session.modified = True   

        # Pass the data to the compare_cultures route
        return render_template("metallurgy.html", culture1=culture1,
                                                    culture2=culture2,
                                                    culture1_data=culture1_data,
                                                    culture2_data=culture2_data,
                                                    username=username)

@app.route("/textiles", methods=["POST"])
def textiles():
    if "username" not in session:
        return redirect(url_for("login"))
    else:
        username = session["username"]

        # Get the names for play cultures selected
        culture1 = session["play_cultures"][0]
        culture2 = session["play_cultures"][1]

        # Get the data from the database
        db = getattr(g, '_database', None)

        # If the database is not connected:
        if db is None:
            # Connect to the database              
            db = g._database = sqlite3.connect('cultures.db')

        # Get the data from the database
        cursor = db.cursor()

        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture1,))
        culture1_data = cursor.fetchone()   
        
        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture2,))
        culture2_data = cursor.fetchone()  

        # Close the database
        db.close()

        # Update the session
        session.modified = True

        # Pass the data to the compare_cultures route
        return render_template("textiles.html", culture1=culture1,
                                                    culture2=culture2,
                                                    culture1_data=culture1_data,
                                                    culture2_data=culture2_data,
                                                    username=username)
                                                    
@app.route("/architecture", methods=["POST"])
def architecture():
    if "username" not in session:
        return redirect(url_for("login"))
    else:
        username = session["username"]

        # Get the names for play cultures selected
        culture1 = session["play_cultures"][0]
        culture2 = session["play_cultures"][1]

        # Get the data from the database
        db = getattr(g, '_database', None)

        # If the database is not connected:
        if db is None:
            # Connect to the database              
            db = g._database = sqlite3.connect('cultures.db')

        # Get the data from the database
        cursor = db.cursor()

        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture1,))
        culture1_data = cursor.fetchone()   
        
        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture2,))
        culture2_data = cursor.fetchone()  

        # Close the database
        db.close()

        # Update the session 
        session.modified = True

        # Pass the data to the compare_cultures route
        return render_template("architecture.html", culture1=culture1,
                                                    culture2=culture2,
                                                    culture1_data=culture1_data,
                                                    culture2_data=culture2_data,
                                                    username=username)

@app.route("/others", methods=["POST"])
def others():
    if "username" not in session:
        return redirect(url_for("login"))
    else:
        username = session["username"]

        # Get the names for play cultures selected
        culture1 = session["play_cultures"][0]
        culture2 = session["play_cultures"][1]

        # Get the data from the database
        db = getattr(g, '_database', None)

        # If the database is not connected:
        if db is None:
            # Connect to the database              
            db = g._database = sqlite3.connect('cultures.db')

        # Get the data from the database
        cursor = db.cursor()

        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture1,))
        culture1_data = cursor.fetchone()   
        
        # Get the data from the database
        cursor.execute("SELECT * FROM cultures WHERE name = ?", (culture2,))
        culture2_data = cursor.fetchone()  

        # Close the database
        db.close()

        # Update the session
        session.modified = True

        # Pass the data to the compare_cultures route
        return render_template("others.html", culture1=culture1,
                                                    culture2=culture2,
                                                    culture1_data=culture1_data,
                                                    culture2_data=culture2_data,
                                                    username=username)

# Function to connect our app to the sqlite database
def get_db():   
    
    # Access the database and store the data in a variable called db
    db = getattr(g, '_database', None)
    
    # If the database is not connected:
    if db is None:    
        # Connect to the database              
        db = g._database = sqlite3.connect('cultures.db')   
        
        # Create a cursor object to execute sql commands
        cursor = db.cursor()

        # Select all the items from the table
        cursor.execute("select name from cultures")    

        # Fetch (search) all the data from the table and store it in a tuple called all_data
        all_data = cursor.fetchall()         

        # Get the string inside the tuple           
        all_data = [str(val[0]) for val in all_data]       

        # Copy the data from the database to the shopping list
        play_list = all_data.copy()     

        # Shuffle the data            
        random.shuffle(play_list) 

        # Get the first 5 items from the shopping list                  
        play_list = play_list[:2]               

    # Return a tuple of the data
    return all_data, play_list         


# Function called when the app is closed
@app.teardown_appcontext    
def close_connection(exception):

    # Access the database and store the data
    db = getattr(g, '_database', None)  
    
    # if the database is connected, close it    
    if db is not None:                      
        db.close()                  


# Function to create the database
if __name__ == '__main__':                   
    app.run(debug=True)    # Run the app in debug mode                           

