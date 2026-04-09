from flask import Flask, render_template, request, jsonify, redirect, session
import pickle

app = Flask(__name__)
app.secret_key = "secret123"

# Load ML model
model = pickle.load(open("train_model.p", "rb"))

# Store ESP32 data
sensor_data = {
    "aqi": 0,
    "temp": 0,
    "hum": 0
}

# LOGIN
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "1234":
            session["user"] = username
            return redirect("/dashboard")
        else:
            return "Invalid Login"

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user" not in session:
        return redirect("/")

    prediction = None

    if request.method == "POST":
        year = request.form.get("year")

        if year:
            year = int(year)
            prediction = model.predict([[year]])[0]

    return render_template("dashboard.html", prediction=prediction)


# LOGOUT
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


# ESP32 DATA
@app.route("/update_data", methods=["POST"])
def update_data():
    global sensor_data

    data = request.get_json()

    sensor_data["aqi"] = data.get("aqi", 0)
    sensor_data["temp"] = data.get("temp", 0)
    sensor_data["hum"] = data.get("hum", 0)

    return jsonify({"status": "ok"})


# LIVE DATA FETCH
@app.route("/get_data")
def get_data():
    return jsonify(sensor_data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)