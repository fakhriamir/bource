import json
import time,random
from datetime import timedelta
import flask
import requests
from captcha.image import ImageCaptcha
from flask import session,Blueprint, jsonify, redirect, render_template, request,send_file, url_for
from Tools.Validator import *
from Tools.bootgrid import BootgridServerSide
from Model import *
from Tools.tools import *
from Tools.indicators.indicators import *
apiroute = Blueprint('apiroute', __name__)


@apiroute.route("/favicon.ico")
def favicon():
    return send_file('static/img/logo.png', mimetype='image/png')

@apiroute.route("/analytics.js")
def analytics():
    return {}

@apiroute.route("/api/getsymble/<int:type>/<string:searchstr>/", methods=['GET'])
@validate_params(
    Param('searchstr', PATH, str),
    Param('type', PATH, int)
)
def getsymble(searchstr,type):
    if not is_int(type):
        return ""
    data = Symbole_Search(convert_en_characters(searchstr))
    outtext = ""
    if type==0:
        for item in data:
            outtext += "<li><a href='/view/%s/'>%s (%s)</a></li>" % ( item.uid, item.symbol, item.name)
        if outtext=="":
            return "<ul><li>موردی یافت نشد</li></ul>"
        else:
            return "<ul>"+outtext+"</ul>"
    elif type==1:
        return ""

@apiroute.route("/api/getprice/chart/<int:bid>", methods=['POST'])
def getpricechart(bid):
    if not is_int(bid):
        return ""
    idata = moving_average(pdgetClosePrice(bid,5000),10,1)
    idata = moving_average(idata,20,2)
    idata = moving_average(idata,120,3)
    idata = exponential_moving_average(idata,10,1)
    idata = exponential_moving_average(idata,20,2)
    idata = exponential_moving_average(idata,120,3)
    idata = momentum(idata,10)
    idata = rate_of_change(idata,10)
    idata = average_true_range(idata,21)
    idata = bollinger_bands(idata,10)
    idata = ppsr(idata)
    idata = stochastic_oscillator_k(idata)
    idata = stochastic_oscillator_d(idata,10)
    idata = trix(idata,10)
    idata = average_directional_movement_index(idata,14,14)
    idata = macd(idata,12,26)
    idata = mass_index(idata)
    idata = vortex_indicator(idata,10)
    #idata = kst_oscillator(idata,10)
    idata = relative_strength_index(idata,10)
    idata = true_strength_index(idata,25,13)
    idata = accumulation_distribution(idata,10)
    idata = chaikin_oscillator(idata)
    idata = money_flow_index(idata,10)
    idata = on_balance_volume(idata,10)
    idata = force_index(idata,13)
    idata = ease_of_movement(idata,14)
    idata = commodity_channel_index(idata,20)
    idata = coppock_curve(idata,10)
    idata = keltner_channel(idata,20)
    idata = ultimate_oscillator(idata)
    idata = donchian_channel(idata,10)
    idata = standard_deviation(idata,10)
    idata=ZigZag(idata)
    #dt = pd.Series(date_int_to_date(idata['edate']), name='date' )
    #idata = idata.join(dt)
    #idata['date'] = pd.to_datetime(idata['edate'], format='%Y-%m-%d')
    #list(idata.columns) لیست کالمن
    #print(idata["ZigZag"])
    return idata.to_json(orient="columns",date_format="iso")

@apiroute.route("/api/getprice/view/", methods=['GET', 'POST'])
def getprice():
    #print(request.form)
    data = BootgridServerSide(request, Price)  # .SearchData()
    data.SortData()
    return data.JsonResponse()
    #print(data)
    #data = getSymbolePrice("957a5773-7aae-4a79-8c50-1ff4ddb1d16b")

@apiroute.route("/api/suggestion/vote/<int:sid>/<string:vote>", methods=['GET', 'POST'])
def getSuggestion(sid,vote):
    if not is_int(sid):
        return {"res":0,"resm":"شما باید در سیستم وارد شده باشید"}
    if not getISUserLogin():
        return {"res":0,"resm":"شما باید در سیستم وارد شده باشید"}

    usersid=getLoginUserID()
    v=1
    if(vote=="n"):
        v=-1
    if checkusersuggestion(sid,usersid):
        return {"res":0,"resm":"شما قبلا به این پیشنهاد رای دادید"}
    sv=Suggestionvote(usersid=usersid,sid=sid,vote=v)
    AddSuggestionvote(sv)
    return {"res":1,"resm":""}

#http://nbx.ir/api/user/verifysmsauto/$TEXT/$FROM
@apiroute.route("/api/user/verifysmsauto/<string:text>/<string:fromno>", methods=['GET'])
@validate_params(
    Param('text', PATH, str, MaxLength(33),MinLength(31)),
    Param('fromno', PATH, str, MaxLength(33),MinLength(31))
)
def active_sms(text,fromno):
    #http://127.0.0.1:5000/api/user/verifysmsauto/11230/989395510287
    #9830005785
    #https://nbx.ir/user/verifysmsauto/$TEXT/$FROM
    try:
        text = convert_fa_numbers(convert_ar_numbers(text))
        fromno = fromno[2:]
        if((not is_int(text)) or (not is_int(fromno))):
            return
        
        vcode = int(text)
        vcode = int((vcode-210)/5510)
        fromno = int(fromno)
        activeUser(vcode,fromno)
        return "OK", 200

    except:
        return "", 400
    
@apiroute.route("/api/capcha/<string:page>/cap.png")
@validate_params(
    Param('page', PATH, str, MaxLength(33),MinLength(31)),
)
def capchaimage(page):
    image = ImageCaptcha(fonts=['g:/python/Bource/static/webfonts/BTitrBold.ttf', 'g:/python/Bource/static/webfonts/BHoma.ttf'])
    rand = random.randrange(1111,9999)
    session["capthca_%s" %page]=rand

    data = image.generate(str(rand))
    #image.write('1234', 'out.png')
    return send_file(data, mimetype='image/png')

#sggstion add
@apiroute.route("/api/sugg", methods = ['POST'])
def addsuggestion():
    if not getISUserLogin():
        return {"res":0,"resm":"شما باید در سیستم وارد شده باشید"}
    data = request.get_json()
    stit = data["stitle"]
    stext = data["stext"]
    stype = data["stype"]
   
    if checkspcharacter(stype) or checkspcharacter(stype):
        return {"res":0,"resm":"لطفا از کاراکتر های خاص استفاده نکنید"}
    if stit=="" or stext=="":
        return {"res":0,"resm":"عنوان و متن پیام نباید خالی باشد"}
        
    sugg = Suggestion(type=stype,edate=datetime.now(),title=stit,text=stext,usersid=getLoginUserID())
    addSuggestion(sugg)

    return {"res":1,"resm":"با موفقیت اضافه شد"}
