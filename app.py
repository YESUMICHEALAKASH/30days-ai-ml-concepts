
from flask import Flask, render_template, request, redirect, send_from_directory, session
import sqlite3, os

app = Flask(__name__)
app.secret_key = "secret"

def db():
    return sqlite3.connect("movies.db")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        con = db()
        cur = con.cursor()
        cur.execute("SELECT role FROM users WHERE username=? AND password=?", (u,p))
        user = cur.fetchone()

        if user:
            session["role"] = user[0]
            return redirect("/admin" if user[0]=="admin" else "/user")
    return render_template("login.html")

# ADMIN PANEL
@app.route("/admin", methods=["GET","POST"])
def admin():
    if session.get("role") != "admin":
        return redirect("/")

    con = db()
    cur = con.cursor()

    if request.method == "POST":
        title = request.form["title"]
        file = request.files["movie"]
        file.save("static/movies/"+file.filename)
        cur.execute("INSERT INTO movies(title,filename) VALUES(?,?)",
                    (title,file.filename))
        con.commit()

    cur.execute("SELECT * FROM movies")
    movies = cur.fetchall()
    return render_template("admin.html", movies=movies)

@app.route("/delete/<int:id>")
def delete(id):
    con = db()
    cur = con.cursor()
    cur.execute("DELETE FROM movies WHERE id=?", (id,))
    con.commit()
    return redirect("/admin")

# USER PANEL
@app.route("/user")
def user():
    if session.get("role") != "user":
        return redirect("/")
    con = db()
    cur = con.cursor()
    cur.execute("SELECT * FROM movies")
    movies = cur.fetchall()
    return render_template("user.html", movies=movies)

@app.route("/download/<filename>")
def download(filename):
    return send_from_directory("static/movies", filename, as_attachment=True)

app.run(debug=True)