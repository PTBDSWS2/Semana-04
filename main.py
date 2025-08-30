from flask import Flask, render_template, request
from flask_bootstrap import Bootstrap
from flask_moment import Moment
from datetime import datetime

app = Flask(__name__)
bootstrap = Bootstrap(app)
moment = Moment(app)

@app.route('/')
def index():
    return render_template('index.html', current_time=datetime.utcnow())

@app.route("/user/<username>/<promptuary>/<instituition>")
def user(username, promptuary, instituition):
    return render_template('user.html', username=username, promptuary=promptuary, instituition=instituition)

@app.route('/contextorequisicao/<username>')
def context(username):
    user_agent = request.headers.get('User-Agent')
    remote_addr = request.remote_addr
    host = request.host
    return render_template('contexto.html', username=username, user_agent=user_agent, remote_addr=remote_addr, host=host)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404
