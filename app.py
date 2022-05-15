import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from tempfile import mkdtemp
from werkzeug.security import check_password_hash, generate_password_hash

import datetime                         # import datime module

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")

# Make sure API key is set
if not os.environ.get("API_KEY"):
    raise RuntimeError("API_KEY not set")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""

    # Get user's id
    user_id = session["user_id"]

    # Get the user information
    # Group by symbol and SUM(shares) are used to get the total number of shares of each stock the user owns
    operations_db = db.execute("SELECT symbol, SUM(shares) AS shares, price FROM operations WHERE user_id = :user_id GROUP BY symbol", user_id=user_id)

    # Select cash from the users table
    cash_db = db.execute("SELECT cash FROM users WHERE id = :user_id", user_id=user_id)

    # Get the total cash
    cash = cash_db[0]["cash"]

    # Get the total value of each holding (i.e., shares times price)
    total = 0
    for operation in operations_db:
        shares = operation["shares"]
        price = operation["price"]
        total += shares * price

    gtotal = cash + total

    cashusd = usd(cash)
    gtotalusd = usd(gtotal)

    # return the user's information
    return render_template("index.html", operations=operations_db, cashusd=cashusd, gtotalusd=gtotalusd)


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""

    # Enables a user to buy stocks so long as the user can afford it.

    # When form is submitted via POST:
    if request.method == "POST":

        # Require that a user input a stock’s symbol
        symbol = request.form.get("symbol")

        # if there is not a symbol, display an apology
        if not symbol:
            return apology("Must enter a Symbol")

        # lookup the stock symbol by calling the lookup() function:
        stock_symbol = lookup(symbol.upper())

        # if the lookup() function returns None, display an apology
        if stock_symbol == None:
            return apology("Symbol does not Exist")

        # Require that a user input a number of shares
        # int is used to check the user can only buy whole shares

        try:
            shares = int(request.form.get("shares"))
        except ValueError:
            return apology("shares must be a positive integer", 400)
            
        # shares = int(request.form.get("shares"))

        # Render an apology if shares is blank or does not exist
        #if not shares:
            #return apology("Must provide a number of shares")

        # Ensure shares is a positive integer
        #if shares < 0:
            #return apology("The number of shares must be a positive integer")

        ## Ensure shares is not fractional
        #if shares % 1 != 0:
            #return apology("The number of shares must be a whole number")

        # Ensure shares is numerical
        #if not shares.isnumeric():
            #return apology("The number of shares must be a number")

        # Check if user can afford the stock
        # Calculate the total value of the stock bought by user and store it in a variable
        operation_value = stock_symbol["price"] * shares

        # Get the user id from the session
        user_id = session["user_id"]

        # Get the user's cash data from the database
        user_cash_dic = db.execute("SELECT cash FROM users WHERE id = :user_id", user_id=user_id)

        # Get the value of the user's cash and store in a variable
        user_cash = user_cash_dic[0]["cash"]

        # Check if user cash is enough to buy the stock
        if user_cash < operation_value:
            return apology("You cannot afford this stock")

        # Update the user's cash in the database
        updated_cash = user_cash - operation_value

        db.execute("UPDATE users SET cash = :updated_cash WHERE id = :user_id", updated_cash=updated_cash, user_id=user_id)

        # Get the current date and time when the stock is bought
        date = datetime.datetime.now()

        # Insert the stock bought into the database
        db.execute("INSERT INTO operations (user_id, symbol, shares, price, date) VALUES (:user_id, :symbol, :shares, :price, :date)", user_id=user_id, symbol=stock_symbol["symbol"], shares=shares, price=stock_symbol["price"], date=date)

        # Display a flash message to the user
        flash("You Bought the share!")

        # Redirect user to index page
        return redirect("/")

    # If user reached route via GET:
    else:
        return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""

    # Show history of transactions

    # Get the user id from the session
    user_id = session["user_id"]

    # Get the user's operations from the database
    operations = db.execute("SELECT * FROM operations WHERE user_id = :user_id", user_id=user_id)

    # return the user's transactions
    return render_template("history.html", operations=operations)



@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":

        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], request.form.get("password")):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""

    # Allows a user to look up a stock’s current price.

    # When requested via POST, require that a user input a stock’s symbol:
    if request.method == "POST":
        symbol = request.form.get("symbol")

        # if there is not a symbol, display an apology
        if not symbol:
            return apology("Must enter a Symbol")

        # lookup the stock symbol by calling the lookup() function:
        stock_symbol = lookup(symbol.upper())

        # if the lookup() function returns None, display an apology
        if stock_symbol == None:
            return apology("Symbol does not Exist")

        # otherwise, render quote.html passing stock’s name, price, and symbol
        return render_template("quoted.html", name=stock_symbol["name"], price=stock_symbol["price"], symbol=stock_symbol["symbol"])

    # When requested via GET, display form to request a stock quote
    else:
        # render the quote.html template, passing the stock symbol as a parameter
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        # Ensure username was submitted
        if not username:
            return apology("Must provide username", 400)

        # Ensure password was submitted
        elif not password:
            return apology("Must provide password", 400)

        # Ensure password confirmation was submitted
        elif not confirmation:
            return apology("Must provide password confirmation", 400)

        # Ensure password and password confirmation match
        elif password != confirmation:
            return apology("passwords do not match", 400)

        # Query database for username
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))

        # Ensure username is not already taken
        if len(rows) != 0:
            return apology("username already taken", 400)

        # Store hash of password
        hash = generate_password_hash(password)

        # try is used to catch the exception of the insertion of the user into the database
        # because it will fail if the username is already taken
        try:
            # Insert the name and the hash of a new user into database
            newuser = db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", username, hash)
        except:
            return apology("username is already taken", 403)

        # Remember which user has logged in
        session["user_id"] = newuser

        # Redirect user to login page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("register.html")

@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""

    # Get the user's id
    user_id = session["user_id"]

    # When requested via POST:
    if request.method == "POST":

        # Require that a user input a stock’s symbol
        symbol = request.form.get("symbol")

        # If there is not a symbol, display an apology
        if not symbol:
            return apology("Must enter a Symbol")

        # lookup the stock symbol by calling the lookup() function:
        stock_symbol = lookup(symbol.upper())

        # if the lookup() function returns None, display an apology
        if stock_symbol == None:
            return apology("Symbol does not Exist")

        # Require that a user input a number of shares
        shares = int(request.form.get("shares"))

        # Make sure the user entered a number of shares
        if not shares:
            return apology("Must enter a number of shares")

        # Render an apology if the input is not a positive integer.
        elif shares < 0:
            return apology("Must enter a positive number of shares")

        # Calculate the total value of the stock sold by user and store it in a variable
        operation_value = stock_symbol["price"] * shares

        # Get the user's cash data from the database
        user_cash_dic = db.execute("SELECT cash FROM users WHERE id = :user_id", user_id=user_id)

        # Store in a variable the value of the user's cash in the database
        user_cash = user_cash_dic[0]["cash"]

        # Query database for the number of shares of the stock the user owns
        shares_owned_db = db.execute("SELECT shares FROM operations WHERE user_id = ? AND symbol = ? GROUP BY symbol", user_id, symbol)

        # Get the number of shares the user owns
        shares_owned = shares_owned_db[0]["shares"]

        if shares_owned == None:
            return apology("You do not own any shares of this stock")

        elif shares > shares_owned:
            return apology("You do not own that many shares")

        # Calculate the new cash value of the user
        updated_cash = user_cash + operation_value

        # Update the user's cash in the database
        db.execute("UPDATE users SET cash = :updated_cash WHERE id = :user_id", updated_cash=updated_cash, user_id=user_id)

        # Get the current date and time when the stock is sold
        date = datetime.datetime.now()

        # Insert the stock sold into the database
        db.execute("INSERT INTO operations (user_id, symbol, shares, price, date) VALUES (?, ?, ?, ?, ?)", user_id, symbol, (-1)*shares, stock_symbol["price"], date)

        # Display a flash message to the user
        flash("Sold!")

        # Redirect user to index page
        return redirect("/")

    else:
        # When requested via GET, display a form to sell shares of stock
        # Get the symbols of the stocks the user owns
        symbols_user = db.execute("SELECT symbol FROM operations WHERE user_id = ? GROUP BY symbol HAVING SUM(shares) > 0", user_id)

        # Render sell.html passing the symbols of the stocks the user owns as a parameter
        # the loop is used to display the symbols of the stocks the user owns in a dropdown menu
        return render_template("sell.html", symbols = [row["symbol"] for row in symbols_user])

# User can change their password
@app.route("/changepassword", methods=["GET", "POST"])
@login_required
def changepassword():
    """Change password"""

    # When requested via POST:
    if request.method == "POST":

        # Require that a user input a password
        password = request.form.get("password")

        # If there is not a password, display an apology
        if not password:
            return apology("Must enter a password")

        # Require that a user input a confirmation
        confirmation = request.form.get("confirmation")

        # If there is not a confirmation, display an apology
        if not confirmation:
            return apology("Must enter a confirmation")

        # Ensure password and confirmation match
        elif password != confirmation:
            return apology("passwords do not match")

        # Store hash of password
        hash = generate_password_hash(password)

        # Update the user's password in the database
        db.execute("UPDATE users SET hash = :hash WHERE id = :user_id", hash=hash, user_id=session["user_id"])

        # Display a flash message to the user
        flash("Password changed!")

        # Redirect user to index page
        return redirect("/")

    else:
        # When requested via GET, display a form to change password
        return render_template("changepassword.html")

# User can add cash to their account
@app.route("/addcash", methods=["GET", "POST"])
@login_required
def addcash():
    """Add cash to account"""

    # Get the user's id
    user_id = session["user_id"]

    # When requested via POST:
    if request.method == "POST":

        # Require that a user input a number of cash
        # Cast the input to an integer to avoid string input
        cash = int(request.form.get("cash"))

        # Make sure the user entered a number of cash
        if not cash:
            return apology("Must enter a number of cash")

        # Render an apology if the input is not a positive number.
        elif cash < 0:
            return apology("Must enter a positive number of cash")

        # Get the user's cash data from the database
        user_cash_dic = db.execute("SELECT cash FROM users WHERE id = :user_id", user_id=user_id)

        # Store in a variable the value of the user's cash in the database
        user_cash = user_cash_dic[0]["cash"]

        # Calculate the new cash value of the user
        updated_cash = user_cash + cash

        # Update the user's cash in the database
        db.execute("UPDATE users SET cash = :updated_cash WHERE id = :user_id", updated_cash=updated_cash, user_id=user_id)

        # Display a flash message to the user
        flash("Cash added!")

        # Redirect user to index page
        return redirect("/")

    else:
        # When requested via GET, display a form to add cash
        return render_template("addcash.html")


