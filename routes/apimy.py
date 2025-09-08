import json
import time,random
from datetime import timedelta
from captcha.image import ImageCaptcha
from flask import (Blueprint, jsonify, redirect, render_template, request,send_file, url_for)
from Tools.Validator import *
#from Model.symbols import getBidFromSym
from Model.users import Usersstockgroup,addUsersstockgroup,getUsersstockgroup,delUsersstockgroup,Usersstock,addUsersstock
from Tools.tools import getISUserLogin,checkspcharacter,getLoginUserID,is_int,convertToDate
from Tools.converter import jalali_to_gregorian_int,date_str_to_int
apimyroute = Blueprint('apimyroute', __name__)
@apimyroute.route("/api/my/sa", methods = ['POST'])
def myaddstocks():
    if not getISUserLogin():
        return {"res":0,"resm":"شما باید در سیستم وارد شده باشید"}
    data = request.get_json()
    sahm = data["myssahm"]
    sabad = data["myssabad"]
    count = data["myscount"]
    fee = data["mysfee"]
    date = data["mysdate"]
    zarar = data["myszarar"]
    sood = data["myssood"]
    if checkspcharacter(sahm) or checkspcharacter(sabad):
        return {"res":0,"resm":"لطفا از کاراکتر های خاص استفاده نکنید"}
    if not is_int(count) or not is_int(fee) or not is_int(zarar) or not is_int(sood):
        return {"res":0,"resm":"یکی از اعداد وارد شده در فرم اشتباه است"}
        
    
    us = Usersstock(userid=getLoginUserID(),bid=getBidSymbole(sahm),groupid=sabad,cnt=count,fee=fee,edate=convertToDate(jalali_to_gregorian_int(date_str_to_int(date))),zarar=zarar,sood=sood)
    retid=addUsersstock(us)
    if retid==0:
        return {"res":0,"resm":"عنوان سبد تکراری است"}

    return {"res":1,"resm":"با موفقیت اضافه شد"}

@apimyroute.route("/api/my/sag", methods = ['POST'])
def myaddstocksgroup():
    if not getISUserLogin():
        return {"res":0,"resm":"شما باید در سیستم وارد شده باشید"}
    data = request.get_json()
    name = data["name"]
    if checkspcharacter(name):
        return {"res":0,"resm":"لطفا از کاراکتر های خاص استفاده نکنید"}
    if len(name)>32:
        return {"res":0,"resm":"طول عنوان سبد بزرگتر از 32 کاراکتر می باشد"}
    
    usg = Usersstockgroup(userid=getLoginUserID(),name=name)
    retid=addUsersstockgroup(usg)
    if retid==0:
        return {"res":0,"resm":"عنوان سبد تکراری است"}

    return {"res":1,"resm":"با موفقیت اضافه شد"}

@apimyroute.route("/api/my/sagl", methods = ['POST'])
def myaddstocksgroupList():
    if not getISUserLogin():
        return {"res":0,"resm":"شما باید در سیستم وارد شده باشید"}
    
    usg = getUsersstockgroup(getLoginUserID())
    return usg

@apimyroute.route("/api/my/sagld", methods = ['POST'])
def myaddstocksgroupListdelete():
    if not getISUserLogin():
        return {"res":0,"resm":"شما باید در سیستم وارد شده باشید"}
    data = request.get_json()
    name = data["id"]
    if not is_int(name):
        return {"res":0,"resm":"شما باید در سیستم وارد شده باشید"}
    
    retid= delUsersstockgroup(int(name),getLoginUserID())
    if retid==0:
        return {"res":0,"resm":"شما باید در سیستم وارد شده باشید"}
    return {"res":1,"resm":"رکورد با موفقیت حذف شد"}