from flask import Flask, render_template
import os

app = Flask(__name__)
STATIC_BASE = os.environ.get('STATIC_BASE', '/static')

@app.route('/')
def home():
    return render_template('index.html', static_base=STATIC_BASE)