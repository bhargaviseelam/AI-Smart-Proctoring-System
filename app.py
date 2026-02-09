
from flask import Flask, request
from ultralytics import YOLO
import os

app = Flask(_name_)

@app.route('/')
def home():
    return "AI Proctoring System is Live!"

if _name_ == '_main_':
    app.run(debug=True)
