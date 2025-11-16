from flask import Flask, render_template

app = Flask(__name__)

@app.get("/")
@app.get("/home")
@app.get("/index")
def home():
    return render_template("home.html")


@app.get("/about")
def about():
    return render_template("about.html")

@app.get("/contact")
def contact():
    author = "Mat"
    return render_template("contact.html", author = author )

if __name__ == "__main__":
    app.run(debug=True, port=5001)