import functools
from datetime import datetime, timedelta

from flask import Flask

app = Flask(__name__)

counts = 0
def decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        global counts
        res = func(*args, **kwargs)
        counts += 1
        return res
    return wrapper


@app.route('/hello_user')
@decorator
def hello_world():
    return 'Hello World!'

@app.route('/car_list')
def car():
    return ["BMV", "MERCEDES", "VOLKSWAGEN"]

@app.route("/time")
def time():
    return str(datetime.now())

@app.route("/time_1")
def time_1():
    return str(datetime.now() + timedelta(hours=1))

@app.route("/count")
def count():
    return {"count": counts}

if __name__ == '__main__':
    app.run(debug=True)