from database import db
from flask import Blueprint, render_template 
from flask import request, jsonify, redirect, url_for, current_app
from variable import * 

views = Blueprint(__name__, "views")
urlDb = DB_URL

@views.route("/")
def home():
    return render_template("index.html")


@views.route("/data")
def get_data():
    return db(user='root', pwd='', url=urlDb, db=DB_NAME).select(
        "SELECT * FROM " + DB_TABLE + " ORDER BY timestamp DESC")


