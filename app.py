from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from cryptography.fernet import Fernet

# ---------------- APP SETUP ----------------

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Database (SQLite stored in instance folder automatically)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///vault.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ---------------- ENCRYPTION KEY ----------------

with open("key.key", "rb") as f:
    key = f.read()

cipher = Fernet(key)

# ---------------- DATABASE MODELS ----------------

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

class Credential(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    website = db.Column(db.String(120), nullable=False)
    username = db.Column(db.String(120), nullable=False)
    password = db.Column(db.String(300), nullable=False)

# ---------------- ROUTES ----------------

@app.route("/")
def home():
    return redirect(url_for("login"))

# ---------------- ADD ----------------
@app.route("/add", methods=["GET", "POST"])
def add():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        website = request.form["website"]
        username = request.form["username"]
        password = request.form["password"]

        encrypted = cipher.encrypt(password.encode()).decode()

        new_cred = Credential(
            website=website,
            username=username,
            password=encrypted
        )

        db.session.add(new_cred)
        db.session.commit()

        return redirect(url_for("dashboard"))

    return render_template("add.html")
# ---------------- REGISTER ----------------

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        hashed = generate_password_hash(password)

        new_user = User(username=username, password=hashed)
        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")

# ---------------- LOGIN ----------------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            session["user"] = username
            return redirect(url_for("dashboard"))
        else:
            return "Invalid credentials"

    return render_template("login.html")

# ---------------- DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    creds = Credential.query.all()

    decrypted_creds = []

    for c in creds:
        try:
            decrypted_password = cipher.decrypt(c.password.encode()).decode()
        except:
            decrypted_password = "ERROR"

        decrypted_creds.append({
            "website": c.website,
            "username": c.username,
            "password": decrypted_password
        })

    return render_template("dashboard.html", creds=decrypted_creds)

# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

# ---------------- INIT DB (ONE TIME USE) ----------------

@app.route("/init-db")
def init_db():
    db.create_all()
    return "Database created!"

# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(debug=True)