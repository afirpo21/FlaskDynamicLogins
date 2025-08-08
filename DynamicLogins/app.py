from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dummy student data
students = {
    "Aaron": {
        "password": "1234",
        "marks": 95,
        "message": "Congratulations on being the topper!",
        "result_class": "topper"
    },
    "Harshit": {
        "password": "12332",
        "marks": 65,
        "message": "You need to work harder.",
        "result_class": "needs-improvement"
    },
    "Vikas": {
        "password": "2332",
        "marks": 78,
        "message": "You're on the right path. Keep going!",
        "result_class": "on-track"
    }
}


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = students.get(username)
        if user and user["password"] == password:
            return redirect(url_for("result", username=username))
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


@app.route("/result/<username>")
def result(username):
    user = students.get(username)
    if not user:
        return "User not found", 404

    return render_template(
        "results.html",
        name=username,
        marks=user["marks"],
        message=user["message"],
        result_class=user["result_class"]
    )


if __name__ == "__main__":
    app.run(debug=True)