from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def mainRuta():
    return "<marquee>Hola</marquee>";

@app.route("/saludo")
def saluda():
    return "<center><H1>SALUDOS</H1></center>";

@app.route("/hello/")
@app.route("/hello/<name>")
def hello(name=None):
    return render_template("hello.html", person=name);
