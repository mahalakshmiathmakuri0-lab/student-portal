from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"

students = {
    "25nu1a0568": {
        "password": "1234",
        "name": "Madhavi",
        "roll": "25NU1A0568",
        "branch": "CSE",
        "year": "1st Year",
        "section": "A",
        "Father":"sattiraju",
        "Mother":"varalakshmi",
        "phone": "9876543210",
        "email": "madhu@gmail.com",
        "address": "warangal",
        "attendance": {
            "M1": "92%",
            "EG": "88%",
            "C": "90%",
            "Physics": "95%",
            "BCME": "89%"
        },
        "marks_table": [
            ["M1", 22, 23, 28, 62, 90, "Pass"],
            ["EG", 20, 22, 26, 59, 85, "Pass"],
            ["C", 21, 22, 27, 60, 87, "Pass"],
            ["Physics", 23, 22, 29, 64, 93, "Pass"],
            ["BCME", 19, 21, 25, 56, 81, "Pass"]
        ],
        "backlogs": "No Backlogs"
    },

    "25nu1a0569": {
        "password": "1234",
        "name": "ramya",
        "roll": "25NU1A0569",
        "branch": "CSE",
        "year": "1st Year",
        "section": "A",
        "Father":"raju",
        "Mother":"raaji",
        "phone": "9876500000",
        "email": "ramya@gmail.com",
        "address": "karimnagar",
        "attendance": {
            "M1": "85%",
            "EG": "80%",
            "C": "83%",
            "Physics": "79%",
            "BCME": "88%"
        },
        "marks_table": [
            ["M1", 18, 20, 24, 55, 79, "Pass"],
            ["EG", 19, 18, 23, 52, 75, "Pass"],
            ["C", 20, 21, 25, 58, 83, "Pass"],
            ["Physics", 17, 18, 22, 50, 72, "Pass"],
            ["BCME", 21, 22, 26, 59, 85, "Pass"]
        ],
        "backlogs": "No Backlogs"
    },

    "25nu1a0570": {
        "password": "1234",
        "name": "Rahul",
        "roll": "25NU1A0570",
        "branch": "CSE",
        "year": "1st Year",
        "section": "A",
        "Father":"kamal",
        "Mother":"kamala",
        "phone": "9876511111",
        "email": "rahul@gmail.com",
        "address": "prakasam",
        "attendance": {
            "M1": "78%",
            "EG": "82%",
            "C": "80%",
            "Physics": "76%",
            "BCME": "79%"
        },
        "marks_table": [
            ["M1", 17, 18, 22, 50, 72, "Pass"],
            ["EG", 18, 19, 23, 52, 75, "Pass"],
            ["C", 19, 20, 24, 55, 78, "Pass"],
            ["Physics", 16, 17, 21, 48, 70, "Pass"],
            ["BCME", 18, 19, 22, 51, 73, "Pass"]
        ],
        "backlogs": "No Backlogs"
    },

    "25nu1a0571": {
        "password": "1234",
        "name": "Divya",
        "roll": "25NU1A0571",
        "branch": "CSE",
        "year": "1st Year",
        "section": "A",
        "Father":"venkat",
        "Mother":"venkateswari",
        "phone": "9876522222",
        "email": "divya@gmail.com",
        "address": "Nellore",
        "attendance": {
            "M1": "91%",
            "EG": "89%",
            "C": "92%",
            "Physics": "90%",
            "BCME": "94%"
        },
        "marks_table": [
            ["M1", 23, 24, 28, 65, 92, "Pass"],
            ["EG", 22, 23, 27, 62, 89, "Pass"],
            ["C", 24, 23, 28, 66, 93, "Pass"],
            ["Physics", 22, 23, 27, 62, 90, "Pass"],
            ["BCME", 23, 24, 29, 66, 95, "Pass"]
        ],
        "backlogs": "No Backlogs"
    },

    "25nu1a0572": {
        "password": "1234",
        "name": "Kiran",
        "roll": "25NU1A0572",
        "branch": "CSE",
        "year": "1st Year",
        "section": "A",
        "Father":"suresh",
        "Mother":"eswari",
        "phone": "9876533333",
        "email": "kiran@gmail.com",
        "address": "Nellore",
        "attendance": {
            "M1": "65%",
            "EG": "70%",
            "C": "68%",
            "Physics": "60%",
            "BCME": "66%"
        },
        "marks_table": [
            ["M1", 14, 15, 18, 40, 58, "Fail"],
            ["EG", 16, 17, 20, 45, 65, "Pass"],
            ["C", 15, 16, 19, 42, 60, "Pass"],
            ["Physics", 13, 14, 17, 38, 55, "Fail"],
            ["BCME", 15, 16, 18, 41, 59, "Pass"]
        ],
        "backlogs": "2 Subjects"
    }
}

timetable_data = {
    "Monday": ["M1", "EG", "C", "Physics"],
    "Tuesday": ["BCME", "M1", "Physics", "EG"],
    "Wednesday": ["C", "BCME", "M1", "Lab"],
    "Thursday": ["Physics", "C", "EG", "M1"],
    "Friday": ["Lab", "M1", "BCME", "Sports"]
}

exam_schedule = [
    {"subject": "M1", "date": "25-04-2026", "time": "10AM-1PM", "room": "A101"},
    {"subject": "EG", "date": "27-04-2026", "time": "10AM-1PM", "room": "A102"},
    {"subject": "C", "date": "29-04-2026", "time": "10AM-1PM", "room": "B201"},
    {"subject": "Physics", "date": "02-05-2026", "time": "10AM-1PM", "room": "B202"},
    {"subject": "BCME", "date": "05-05-2026", "time": "10AM-1PM", "room": "C301"}
]

def get_logged_in_student():
    user = session.get("user")
    if user:
        return students.get(user)
    return None

@app.route("/", methods=["GET", "POST"])
def login():
    error = ""

    if request.method == "POST":
        username = request.form["username"].lower()
        password = request.form["password"]

        if username in students and students[username]["password"] == password:
            session["user"] = username
            return redirect("/dashboard")
        else:
            error = "Invalid Login"

    return render_template("login.html", error=error)

@app.route("/dashboard")
def dashboard():
    student = get_logged_in_student()
    if not student:
        return redirect("/")
    return render_template("dashboard.html", student=student)

@app.route("/profile")
def profile():
    student = get_logged_in_student()
    if not student:
        return redirect("/")
    return render_template("profile.html", student=student)

@app.route("/attendance")
def attendance():
    student = get_logged_in_student()
    if not student:
        return redirect("/")
    return render_template("attendance.html", student=student)

@app.route("/marks")
def marks():
    student = get_logged_in_student()
    if not student:
        return redirect("/")

    total = 0
    count = 0
    result = "PASS"

    for row in student["marks_table"]:
        total += row[5]
        count += 1
        if row[6] == "Fail":
            result = "FAIL"

    percentage = round(total / count)

    return render_template(
        "marks.html",
        student=student,
        result=result,
        percentage=str(percentage) + "%"
    )

@app.route("/results")
def results():
    return redirect("/marks")

@app.route("/backlogs")
def backlogs():
    student = get_logged_in_student()
    if not student:
        return redirect("/")
    return render_template("backlogs.html", student=student)

@app.route("/timetable")
def timetable():
    student = get_logged_in_student()
    if not student:
        return redirect("/")
    return render_template("timetable.html", student=student, timetable=timetable_data)

@app.route("/exam")
def exam():
    student = get_logged_in_student()

    if not student:
        return redirect("/")

    return render_template("exam.html",
                           student=student,
                           exams=exam_schedule)

@app.route("/assignments")
def assignments():
    student = get_logged_in_student()
    if not student:
        return redirect("/")
    return render_template("assignments.html", student=student)

@app.route("/notifications")
def notifications():
    student = get_logged_in_student()
    if not student:
        return redirect("/")
    return render_template("notifications.html", student=student)

@app.route("/fees")
def fees():
    student = get_logged_in_student()
    if not student:
        return redirect("/")
    return render_template("fees.html", student=student)

@app.route("/settings", methods=["GET", "POST"])
def settings():
    student = get_logged_in_student()
    if not student:
        return redirect("/")

    msg = ""

    if request.method == "POST":
        student["phone"] = request.form["phone"]
        student["email"] = request.form["email"]
        student["address"] = request.form["address"]
        msg = "Updated Successfully"

    return render_template("settings.html", student=student, msg=msg)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)