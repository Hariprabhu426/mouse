from flask import Flask, render_template, request, jsonify
from werkzeug.wsgi import wrap_file
import os

app = Flask(__name__, template_folder='../templates', static_folder='../static')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/move', methods=['POST'])
def move():
    return jsonify({"status": "error", "message": "Mouse control not available in cloud environment"})

@app.route('/click', methods=['POST'])
def click():
    return jsonify({"status": "error", "message": "Mouse control not available in cloud environment"})

@app.route('/right_click', methods=['POST'])
def right_click():
    return jsonify({"status": "error", "message": "Mouse control not available in cloud environment"})

@app.route('/scroll', methods=['POST'])
def scroll():
    return jsonify({"status": "error", "message": "Mouse control not available in cloud environment"})

def handler(event, context):
    return app(event, context)
