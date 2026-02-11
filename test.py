from flask import Flask, render_template,jsonify,redirect

app = Flask(__name__)

@app.route("/")
def hello():
    return jsonify(message="Hello, World!")
@app.route("/about")
def hi():
    return "this is my about page"
@app.route("/")
def contact():
    return ("<h2> Hello My contact number is : 1234567890 </h2>")
@app.route("/user")
def user():
   return "User name is Ayush"
@app.route("/admin")
def admin():
    return redirect("/user")

if __name__ == "__main__":
    app.run(debug=True)
    