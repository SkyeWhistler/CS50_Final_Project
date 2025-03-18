import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


from helpers import format_stock_prices, usd  # Import both functions
@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""
     # Query the user's stocks data (grouping shares and summing their values)
    stock_data = db.execute(
        "SELECT symbol, SUM(shares) AS shares, price FROM "
        "stocks WHERE user_id = ? GROUP BY symbol HAVING SUM(shares) > 0", session["user_id"])

    # Query the user's cash balance
    user_data = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])

    # Get the user's current cash balance
    total_cash = round(user_data[0]['cash'], 2)

    # Calculate the value of the stocks held (shares * current price)
    total_stock_value = 0
    for stock in stock_data:
        stock_price = round(stock['price'], 2)  # Round stock price to 2 decimals
        stock_total = round(stock['shares'] * stock_price, 2)  # Calculate total for this stock
        total_stock_value += stock_total  # Add stock total to total stock value

        # Add the total stock value to the stock data (for display)
        stock['total_price'] = stock_total  # Store the total value for the stock
        stock['total'] = usd(stock_total)  # Format the total value for display

    # Round total_stock_value to 2 decimal places for accuracy
    total_stock_value = round(total_stock_value, 2)

    # Updated cash calculation: user cash - stock total value
    updated_cash = round(total_cash - total_stock_value, 2)

    # Grand total is the sum of updated cash and total stock value
    grand_total = updated_cash + total_stock_value

    # Format the stock prices and totals
    stock_data = format_stock_prices(stock_data)

    # Render the template, passing the correct total cash and stocks data
    return render_template("index.html",
                           stocks=stock_data,
                           cash=usd(updated_cash),
                           total=usd(grand_total))  # Display grand total




@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    # return apology("TODO")
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        # Check for user error
        checkUsername = db.execute("SELECT COUNT(*) FROM users WHERE username = ?", username)
        if not username:
            return apology("missing username")
        elif not password:
            return apology("missing password")
        elif not confirmation:
            return apology("missing confirmation")
        elif checkUsername[0]["COUNT(*)"] == 1:
            return apology("username already exist")
        elif password != confirmation:
            return apology("passwords doesn't match")

        # Put new user inside the database
        db.execute("INSERT INTO users (username, hash) VALUES(?, ?)", username, generate_password_hash(password))

        # Log the user in after registering
        login = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))
        session["user_id"] = login[0]["id"]

        return redirect("/")
    else:
        return render_template("register.html")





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
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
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
    # return apology("TODO")
     # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Search details about the stock
        stock = lookup(str(request.form.get("symbol")))

        # Check for empty field
        if not stock:
            return apology("Invalid symbol!")

        # Format price
        stock["price"] = usd(stock["price"])

        return render_template("quoted.html", stock=stock)

    # User reached route via GET (as by clicking a link or via redirect)
    return render_template("quote.html")




@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
            # return apology("TODO")
    if request.method == "POST":
        symbol = request.form.get("symbol")
        shares = request.form.get("shares")

        if not symbol:
            return apology("sorry, you must provide symbol")
        if not shares:
            return apology("Sorry, you must provide shares")
        if not shares.isdigit():
            return apology("shares not valid")

        shares = int(float(shares))

        if shares <=0:
            return apology("shares not valid")
        stock_data = lookup(symbol)

        if not stock_data:
            return apology("Sorry, symbol not found")

        user_data = db.execute(
            "SELECT cash FROM users WHERE id = ?", session["user_id"])
        # We work out how much the user have to spend to buy this stock
        total_price = stock_data['price'] * shares
        # We get the user's balance, and check if they can afford it.
        # If the user_data[0]["cash"] is more than total price, buy the stock
        cash_remaining = user_data[0]["cash"] - total_price
        print(user_data[0]["cash"], total_price, user_data[0]["cash"] >= total_price)
        if user_data[0]["cash"] < total_price:
            print(user_data)
            return apology("You do not have enought money to complete this purchase")


        db.execute("INSERT INTO stocks (user_id, symbol, price, shares, total_price, date_created) VALUES(?, ?, ?, ?, ?, datetime('now'))",
                   session["user_id"],
                   stock_data['symbol'],
                   stock_data ['price'],
                   shares,
                   total_price
                   )

        db.execute("UPDATE users SET cash = ? WHERE id = ?",
                cash_remaining, session["user_id"])

        flash("Purchase completed successfully!")
        return redirect("/")
    return render_template("buy.html")



@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    # return apology("TODO")
    if request.method == "POST":
        symbol = request.form.get("symbol")
        shares = request.form.get("shares")

        # Ensure user has selected a stock symbol
        if not symbol:
            return apology("Please provide symbol")

        # Ensure user has entered a number of shares
        if not shares:
            return apology("Please provide shares")

        # Ensure shares is a valid positive integer
        try:
            shares = int(shares)
            if shares <= 0:
                raise ValueError
        except ValueError:
            return apology("The number of shares must be a positive")

        # Look up the current price of the stock
        stock_data = lookup(symbol)

        if not stock_data:
            return apology("Symbol not found")

        # Query for user's owned shares and current cash balance
        user_data = db.execute(
            "SELECT SUM(s.shares) AS total_shares, u.cash FROM users u "
            "JOIN stocks s ON u.id = s.user_id "
            "WHERE u.id = ? AND s.symbol = ?",
            session["user_id"], symbol)
        print(user_data)
        # user_data = db.execute(
        #     "SELECT s.shares, u.cash FROM users u "
        #     "JOIN stocks s ON u.id = s.user_id "
        #     "WHERE u.id = ? AND s.symbol = ?",
        #     session["user_id"], symbol)

        # Ensure user owns shares of the stock
        if not user_data or user_data[0]['total_shares'] <= 0:
            return apology("Sorry, you do not own any shares of this stock")

        # Ensure the user owns enough shares to sell
        total_shares = user_data[0]['total_shares']
        if total_shares < shares:
            return apology("Not enough shares to complete the sale")

        # if user_data[0]['shares'] < shares:
        #     return apology("Not enough shares to complete the sale")


        # Calculate the total price of the sale
        total_price = stock_data['price'] * shares
        new_cash = total_price + user_data[0]['cash']

        # Record the sale in the stocks table with negative shares
        db.execute(
            "INSERT INTO stocks (user_id, symbol, price, shares, total_price, date_created) "
            "VALUES (?, ?, ?, ?, ?, datetime('now'))",
            session["user_id"],
            stock_data['symbol'],
            stock_data['price'],
            -shares,  # Negative to indicate a sale
            -total_price  # Negative total price for sale
        )

        # Update the user's cash balance after the sale
        db.execute("UPDATE users SET cash = ? WHERE id = ?", new_cash, session["user_id"])

        flash("Successful Sale!")

        # Redirect the user to the homepage
        return redirect("/")

    # On GET request, fetch all the user's stocks to display in the select menu
    user_stocks = db.execute(
        "SELECT symbol FROM stocks WHERE user_id = ? GROUP BY symbol", session["user_id"])

    return render_template("sell.html", stocks=user_stocks)


@app.route("/add", methods=["GET", "POST"])
@login_required
def add():
    """Add money to users account"""

    MAX_DEPOSIT = 10000 # set the users deposit limit

    if request.method =="POST":
        cash = request.form.get("cash")
        if not cash:
            return apology("Please provide cash!")
        try:
            cash = float(cash) #converts the input into a float
        except ValueError:
            return apology("Invalid amount!")

        #check is the deposit exceeds our limit set
        if cash > MAX_DEPOSIT:
            return apology(f"you can't add more than ${MAX_DEPOSIT} at a time!")

        user_data = db.execute(
            "SELECT cash FROM users WHERE id = ?" ,
            session["user_id"]
            )
        total_cash = cash + user_data[0]['cash']

        db.execute("UPDATE users SET cash = ? WHERE id = ?",
                   total_cash,
                   session["user_id"]
                   )
        flash("You have successfully added cash to your account!")

        return redirect("/")
    return render_template("add_cash.html")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    stock_data = db.execute(
    "SELECT symbol, shares, price, total_price, date_created FROM stocks WHERE user_id = ?",
    session["user_id"]
    )
    stock_data = format_stock_prices(stock_data)

    return render_template("history.html", stocks=stock_data)
