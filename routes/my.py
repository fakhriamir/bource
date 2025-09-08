import json
import time,random
from datetime import timedelta
import flask
import requests
from captcha.image import ImageCaptcha
from flask import (Blueprint, jsonify, redirect, render_template, request,send_file, url_for)
from Tools.Validator import *
from Tools.tools import *
from Model.users import getUsersstockgroup
from Model.symbols import SymboleName

myroute = Blueprint('myroute', __name__)

@myroute.route("/my/")
def myRoot():
    if not getISUserLogin():
        return redirect("/login?from=my")
    return render_template("view/my/index.html", document_title="صفحه شخصی")

@myroute.route("/my/stocks/")
def mysaham():
    if not getISUserLogin():
        return redirect("/login?from=my/stocks")
    sn=[]
    for row in SymboleName():
        sn.append(row.symbol)

    return render_template("view/my/stocks.html", document_title="سهام من",sn=sn)

'''
@myroute.route("/my/stocks/", methods=["POST"])
@validate_params(
    Param('name', FORM, str, rules=[MaxLength(32)])
)
def mysahamdata(name):
    if GetSession("error")!="":
        err = GetSession("error")
        session["error"]=""
        return render_template("view/my/stocks.html", error=err)
    if not getISUserLogin():
        return redirect("/login?from=my/stocks")
    return render_template("view/my/stocks.html", document_title="سهام من")
'''
