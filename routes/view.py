from flask import Blueprint, render_template, request, jsonify, redirect, url_for, send_file, abort
from Tools.Validator import *
from Model import *
from Tools.tools import *
from Tools.converter import *
from datetime import datetime
from flask_caching import Cache

import json
cache = Cache()

viewroute = Blueprint('viewroute', __name__)
@viewroute.route('/chart/<int:type>/<string:id>/')
# @cache.cached(timeout=3)
@validate_params(
    Param('type', PATH, int),
    Param('id', PATH, str)
)
def view_chart(type,id):
    curUser=getLoginUserID()
    symbol = getSymbolFromUID(id)
    if curUser<0:
       return "", 403
    return render_template("view/chart.html", document_title="چارت تکنیکال",clientid=GetUserToken(request).decode(),userid=curUser,symbol=symbol)

@viewroute.route('/shakhes/<int:id>/<string:name>/')
# @cache.cached(timeout=3)
@validate_params(
    Param('id', PATH, int),
    Param('name', PATH, str, rules=[MaxLength(64)])
)
def view_shakhes(id,name):
    if not is_int(id):
        redirect("/")
    data,chart = Shakhes_Data(int(id))
    return render_template("view/shakhes.html", document_title=data.name,chart=pandasToJson(chart),data=data)

@viewroute.route('/harmonic-patterns/<string:uid>/')
@viewroute.route('/candlestick-patterns/<string:uid>/')
# @cache.cached(timeout=3)
@validate_params(
    Param('patt', PATH, str, rules=[MaxLength(33)])
)
def Pattern(patt):

    return render_template("view/patterns.html", document_title="پترن ها و الگوریتم ها")

@viewroute.route('/view/<string:uid>/')
# @cache.cached(timeout=3)
@validate_params(
    Param('uid', PATH, str, MaxLength(33), MinLength(31))
)
def view_symbole(uid):
    symbole = getsyminfofull(uid) #Symbols.query.filter_by(uid=uid).first()
    if not symbole:
        return abort(404)
    price = getSymbolePrice(symbole.bid, 1)
    # dinfo=get_dayinfo(symbole.bid)
    # dprice=get_dayprice(symbole.bid)
    # ch=get_clienttype_history(symbole.bid)
    # h=get_history(symbole.bid,1000000)
    lbl = ""
    val = ""
    for p in price:
        lbl = "%s,%s" % (lbl, gregorian_to_jalali_int(date_str_to_int(p.edate, '-')))
        val = "%s,%s" % (val, p.closep)
    lbl = "[%s]" % lbl[1:]
    val = "[%s]" % val[1:]

    #dfb2 = moving_average(pdgetClosePrice(46348559193224090),120)
    #dfb=dfb.sort_values(by=['edate'])
    # print(dinfo)  token= GetToken(request),
    #print(idata.to_json(orient="columns"))
    return render_template("view/assets.html", symbole=symbole, lbl=lbl, val=val,dprice=getTodayPrice(symbole.bid))


@viewroute.route("/activation", methods=["GET", "POST"])
def activation():
    uid = getLoginUserID()
    if(UserMobileIsAvtive(uid)):
        return redirect("/")
    user = getUserInfo(uid)  # GetLoginUserID())
    if(user == None):
        return redirect("/")
    return render_template("view/active.html", document_title="فعال سازی حساب کاربری", mobile=user.mobile, num=((user.id*5510)+210))

@viewroute.route("/suggestion", methods=["GET", "POST"])
def suggestion():
    uid = getLoginUserID()
    sugg = getsuggestion()
    suggbest = getsuggestion(1)
    return render_template("view/suggest.html", document_title="پیشنهادات و انتقادات",uid=uid,sugg=sugg,suggbest=suggbest)



@viewroute.route("/register", methods=["GET"])
def register():
    return render_template("view/register.html", document_title="عضویت")


@viewroute.route("/exit", methods=["GET"])
def exit():
    session["loginUser"] = ""
    session["UserMenu"] = ""
    return redirect("/")


@viewroute.route("/register", methods=["POST"])
@validate_params(
    Param('name', FORM, str, MaxLength(32)),
    Param('mobile', FORM, str, MaxLength(32)),
    Param('email', FORM, str, MaxLength(32)),
    Param('password', FORM, str, MaxLength(32)),
    Param('captcha', FORM, str, MaxLength(32))
)
def registerform(name, mobile, email, password, captcha):
    if (not is_int(captcha) or captcha == "" or int(convert_fa_numbers(captcha)) != session["capthca_register"]):
        return render_template("view/login.html", error="کد امنیتی وارد شده صحیح نمی باشد")

    mobile = convert_fa_numbers(convert_ar_numbers(mobile))
    exist = Users.query.filter_by(mobile=mobile).first()
    if exist:
        return render_template("view/register.html", error="شماره موبایل وارد شده تکراری می باشد", mob=mobile, email=email, name=name)

    exist = Users.query.filter_by(email=email).first()
    if exist:
        return render_template("view/register.html", error="ایمیل وارد شده تکراری می باشد", mob=mobile, email=email, name=name)

    retid = userAdd(Users(name=name, email=email, mobile=mobile, password=password, mobileActive=0,
                          EmailActive=0, isBlock=0, lastIP=request.remote_addr, userType=0, lastLogin=datetime.now()))
    LoginUser(retid, request.remote_addr)
    return redirect("/activation")


@viewroute.route("/login", methods=["POST"])
@validate_params(
    Param('mobile', FORM, str, rules=[MaxLength(32)]),
    Param('password', FORM, str,rules=[MaxLength(32)]),
    Param('captcha', FORM, str, rules=[MaxLength(5)])
)
def login_form(mobile, password, captcha):
    if GetSession("error")!="":
        err = GetSession("error")
        session["error"]=""
        return render_template("view/login.html", error=err)
    exist = None
    if (not is_int(captcha) or captcha == "" or int(convert_fa_numbers(captcha)) != session["capthca_login"]):
        return render_template("view/login.html", error="کد امنیتی وارد شده صحیح نمی باشد")
    # if not captcha.validate():
    #    return render_template("view/login.html", error="کد امنیتی واره شده صحیح نمی باشد")
    if mobile.find('@') == -1:
        mob = is_int(mobile)
        if(mob):
            exist = Users.query.filter_by(mobile=mobile).first()
    else:
        exist = Users.query.filter_by(email=mobile).first()

    if (not exist) or (exist.password != password):
        return render_template("view/login.html", error="نام کاربری و رمز عبور صحیح نمی باشد")

    LoginUser(exist.id, request.remote_addr)
    if exist.mobileActive == 0:
        return redirect("/activation")
    
    if request.args.get('from') !=None:
        return redirect("/%s" %request.args.get('from'))
    return redirect("/")


@viewroute.route("/login", methods=["GET"])
def login_view():

    return render_template("view/login.html", document_title="ورود")
