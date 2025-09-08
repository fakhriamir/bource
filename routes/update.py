from flask import Blueprint,render_template,request, jsonify,redirect,url_for
from Model import *
from Tools.downdata import *
from Tools.predict import *
from Tools.analyze import *
from Tools.indicators.finta import TA
import requests,time,os
from datetime import timedelta
from Tools.StockPricePrediction import *
from Tools.npredict import *
from Tools.predict import *
from matplotlib import pyplot as plt
import time,asyncio
from Tools.indicators.indicators import *
#from arabic_reshaper import reshape
#from bidi.algorithm import get_display
#from flask_session.__init__ import Session
from Tools.EA.ElliotAnalyzer import *
from Tools.EA.Swings import *
updateroute = Blueprint('updateroute', __name__)
@updateroute.route("/shakhes")
def shakhes():
    Shakhes_get_data()

@updateroute.route("/day")
async def day():
    dailyUpdate()
    getAllPrice()
    ##dailyTrade()
    #Shakhes_get_data()
    shareUpdate()
    getMessage()
    await getCodaldata()
@updateroute.route("/codal")
def codal():
    getCodaldata()
    return render_template("view/index.html", document_title="پیش بینی")

@updateroute.route("/bt")
def btest():
    predict3day(46348559193224090)
    return render_template("view/index.html", document_title="پیش بینی")

@updateroute.route("/rcodal")
def repaircodal():
    nulldata=getCodalnullBID()
    for row in nulldata:
        bid=getBidFromSym(row.symbol)
        if bid is None:
            print(row.symbol)
        else:
            updateCodalBID(row.id,bid)

    return render_template("view/index.html", document_title="پیش بینی")

@updateroute.route("/ch5")
def chart5():
    resolation=[5,15,30,60,120]#5
    
    for res in resolation:
        sym = getPriceminbid(res)
        for item in sym:
            get_pricemin(item.bid,item.code,res)
@updateroute.route("/daybuyer")
def daybuyer():
    #http://www.tsetmc.com/tsev2/data/instinfofast.aspx?i=29590002988360984&c=72%20
    daybuyerDown(50792786683910016)
@updateroute.route("/test2")
def test2():
    font = {'family': 'B Zar',
        'color':  'darkred',
        'weight': 'normal',
        'size': 16,
        }
    dfb = moving_average(pdgetClosePrice(46348559193224090,250),10)
    #dfb2 = moving_average(pdgetClosePrice(46348559193224090),120)
    dfb=dfb.sort_values(by=['edate'])
    ax = plt.subplot()
    l1=ax.plot(dfb['edate'],dfb['close'],color='red',label=get_display(reshape('dddd')) )
    l2=ax.plot(dfb['edate'],dfb['MA_10'], color='blue')
    #ax.plot(data=dfb, x='close', kind = 'line', color='blue')
    ax.legend((l1,l2),(get_display(reshape('پایانی')), get_display(reshape('متوسط'))))
    ax.set_xticklabels(dfb['edate'], rotation=90)

    #ax.set_xlabel(get_display(reshape('تاریخ')), fontdict=font)
    ax.set_ylabel(get_display(reshape('قیمت')), fontdict=font)
    ax.set_title(get_display(reshape('میانگین متوسط')), fontdict=font)
    plt.savefig('aaaaaaa.png')
    '''print(datetime.now())
    pncreatetable(114312662654155,'12/20/2020')
    print(datetime.now())
    pricetinycheckfunc(114312662654155,'12/20/2020')
    print(datetime.now())'''


def config_section_map(config, section):
    dict1 = {}
    options = config.options(section)
    for option in options:
        try:
            dict1[option] = config.get(section, option)
            if dict1[option] == -1:
                print("skip: %s" % option)
        except:
            print("exception on %s!" % option)
            dict1[option] = None
    return dict1   
@updateroute.route("/ptest")
def ptest():
    print(os.path.dirname(__file__))
    fdir = os.path.dirname(__file__).replace("routes","")
    symbol=getcustomsymbol()
    edate='3/30/2021'
    for sym in symbol:
        if not checkPredictExist(sym.bid,edate):
            npredictBID(sym.bid,fdir,edate)
    #pred() 
    #getpredict()
@updateroute.route("/mtest")
def mtest():
    #myLSTM(28320293733348826)
    fdir = os.path.dirname(__file__).replace("routes","")
    
    sym = getcustomsymbol()
    for item in sym:
        print(item.bid)
        path = "%s/AI/Model/%i.h5" %(fdir,item.bid)
        if not exists(path):
            try:
                mylstm1(item.bid)
            except:
                print(f'{item.bid} errrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr')
    #mylstm1(28320293733348826)
    return render_template("view/index.html", document_title="پیش بینی")
    
@updateroute.route("/test")
def test():
    CONFIG_FILE= "G:/python/Bource/Tools/EA/Handler_Config.conf"

    #Read in config
    '''config = configparser.ConfigParser()
    config.read(CONFIG_FILE)
    ST_config = {"ATR_Period": "5","Time_Factor": "3","Price_Factor": "1.5","Reference_Price": "HighLow"}#config_section_map(config, "Short_Term")
    IT_config = {"ATR_Period": "10","Time_Factor": "5","Price_Factor": "2.5","Reference_Price": "HighLow"}#config_section_map(config, "Intermediate_Term")
    LT_config = {"ATR_Period":" 10","Time_Factor": "7","Price_Factor": "3.5","Reference_Price": "HighLow"}#config_section_map(config, "Long_Term")
    MT_config = {"ATR_Period": "15","Time_Factor": "10","Price_Factor": "5","Reference_Price": "HighLow"}#config_section_map(config, "Major_Term")
    config_list = [(ST_config, "ST"), (IT_config, "IT"), (LT_config, "LT"), (MT_config, "MT")] #TODO: determine which configs to use this time
    '''
    config = configparser.ConfigParser()
    config.read(CONFIG_FILE)
    ST_config = config_section_map(config, "Short_Term")
    IT_config = config_section_map(config, "Intermediate_Term")
    LT_config = config_section_map(config, "Long_Term")
    MT_config = config_section_map(config, "Major_Term")
    config_list = [(ST_config, "ST"), (IT_config, "IT"), (LT_config, "LT"), (MT_config, "MT")] #TODO: determine which configs to use this time

    #Set up analysis parameters
    typical = config_section_map(config, "Other")["typical"]
    forex_name_template="fnt"
    #for current_config, config_name in config_list:
    #    forex_swing_file =  forex_name_template +  "_swings_" + ".csv"

    for current_config, config_name in config_list:
        forex_swing_file =  forex_name_template + "_swings_" + current_config["atr_period"] + "_" + current_config["time_factor"] + "_" + current_config["price_factor"] + ".csv"
        sg = Swing_Generator("forex_data_file",forex_swing_file, current_config)
        
        #sg = Swing_Generator('a.csv','B.csv', current_config)
        #if(os.path.isfile(forex_swing_file)):
        #    sg.update_swings()
        #else:
        sg.generate_swings()
        #ea = Elliot_Analyzer("pair", "B.csv", "forex_data_file")
        ea = Elliot_Analyzer("pair", forex_swing_file, "forex_data_file")
        analysis_summary = ea.analyze()
        for result in analysis_summary:
            if typical == "1":
                if ea.wave_data[result][1] != "Minimum":
                    ea.export_graphs("b.jpg")
                    #outfile.write("hhh")
            else:
                ea.export_graphs("c.jpg")
                #outfile.write("hhc")

    
    #eventsData1()
   
    #createPartitioning(213980201585084,1)
    #i=0
    #symbol=viewSymbole()
    #for sym in symbol:
        #createPartitioning(int(sym.bid))
    #get_day_detail(35366681030756042,5)
    #Shakhes_get_data()
    #print(viewChart())
    #db_session = DBSession()
    #print(getLoginUserID())
    #session['amir']='amir'
    #print(session["amir"])
    #b = encrypt(b'amirfakhri')
    #print(b)
    #print(decrypt(b))
    #get_day_tinydetail(38547060135156069,20201223)
    #harmonicdetect(25435625417909263)
    #print(TA.ICHIMOKU(result))
   
    #df = pd.DataFrame(columns=['time','open','high','low','close','volume'])
    #for item in result:
    #    df = df.append({'time': item.time,'open': item.open,'high': item.high,'low': item.low,'close': item.close}, ignore_index=True)
    return render_template("view/index.html", document_title="پیش بینی")

@updateroute.route("/harmonicdetect")
def harmonicd():
    sym = getcustomsymbol()
    for item in sym:
        harmonicdetect(item.bid)
        print("update candle %i" %item.bid)
    return render_template("view/index.html", document_title="پیش بینی")        

@updateroute.route("/candeldetect")
def candeld():
    sym = getcustomsymbol()
    for item in sym:
        candeldetect(item.bid)
        print("update candle %i" %item.bid)
        harmonicdetect(item.bid)
        print("update harmonic %i" %item.bid)
    return render_template("view/index.html", document_title="پیش بینی")
        
@updateroute.route("/shareUpdate")#
def shareUpdate():
    sym = Symbole_Loadbid()
    for item in sym:
        get_share_info(item.bid) #افزایش سرمایه ها
        get_share_adjust_info(item.bid) #سود
        print("shareDown %i" %item.bid)
    #return render_template("view/index.html", document_title="پیش بینی")
        
@updateroute.route("/getMessage")#
def getMessage():
    sym = Symbole_Loadbid()
    for item in sym:
        get_messages(item.bid)
        print("getMessages %i" %item.bid)
    #return render_template("view/index.html", document_title="پیش بینی")

@updateroute.route("/loaddatap")
def ldp():
    result = db.session.execute('SELECT bid,edate FROM price where (bid,edate) not in (select bid,edate from buyer) order by edate desc')
    for row in result:
        get_day_tinydetail(row[0],row[1].strftime("%Y%m%d"))
    
    result = db.session.execute('SELECT bid,edate FROM price where (bid,edate) not in (select bid,edate from buyer) order by edate desc')
    for row in result:
        get_day_tinydetail(row[0],row[1].strftime("%Y%m%d"))

    result = db.session.execute('SELECT bid,edate FROM price where (bid,edate) not in (select bid,edate from buyer) order by edate desc')
    for row in result:
        get_day_tinydetail(row[0],row[1].strftime("%Y%m%d"))
        
@updateroute.route("/dailyUpdate")
def dailyUpdate():
    today=datetime.now().strftime("%Y%m%d")
    url='http://www.tsetmc.com/tsev2/data/MarketWatchPlus.aspx'
    data=requests.get(url)
    content = data.content.decode('utf-8')
    DisableAllSimbole()
    parts = content.split('@')
    inst_price = parts[2].split(';')
    for item in inst_price:
        item=item.split(',')
        symbols = Symbols(disable=0,bid=item[0],code=item[1],symbol=item[2],name=item[3],first_price=int(float(item[5])),close_price=int(float(item[6])),last_price=int(float(item[7])),count=item[8],volume=item[9],value=item[10],min_traded_price=int(float(item[11])),max_treaded_price=int(float(item[12])),yesterday_price=int(float(item[13])),eps=item[14],base_volume=item[15],c2=item[16],table_id=item[17],group_id=item[18],max_allowed_price=int(float(item[19])),min_allowed_price=int(float(item[20])),type_of_symbol=item[22],all_count_of_symbol=item[21])
        #get_todayinfo(symbols.bid,today)
        #get_day_tinydetail(symbols.bid,today)
        #get_day_detail(symbols.bid,2)
        exist = Symbols.query.filter_by(code=symbols.code).first()
        if exist:
            #exist.bid=item[0]
            exist.code=item[1]
            #exist.symbol=item[2]
            #exist.name=item[3]
            exist.first_price=item[5]
            exist.close_price=item[6]
            exist.last_price=item[7]
            exist.count=item[8]
            exist.volume=item[9]
            exist.value=item[10]
            exist.min_traded_price=item[11]
            exist.max_treaded_price=item[12]
            exist.yesterday_price=item[13]
            exist.eps=item[14]
            exist.base_volume=item[15]
            exist.c2=item[16]
            exist.table_id=item[17]
            exist.group_id=item[18]
            exist.max_allowed_price=int(float(item[19]))
            exist.min_allowed_price=int(float(item[20]))
            exist.type_of_symbol=item[22]
            exist.all_count_of_symbol=item[21]
            exist.disable=0
            db.session.commit()
            #createPartitioning(symbols.bid)
        else:
            db.session.add(symbols)
            db.session.commit()
            #createPartitioning(symbols.bid)

    """sym = Symbole_Load()
    for item in sym:
        link = 'http://www.tsetmc.com/tsev2/data/TradeDetail.aspx?i=' + str(sym.bid)
        response = requests.get(link)
        json_file = response.text
        xml = ET.fromstring(str(json_file))
    
        for i in xml:
            pricetiny = Pricetiny(bid=id, ord=i[0].text, ptime=i[1].text, vol=i[2].text,
                    price=int(float(i[3].text)), edate=datetime.today().strftime('%Y-%m-%d'))
            addPricetiny(pricetiny)"""
    #return redirect(url_for('main'))

@updateroute.route("/getsymdata")###
def getsymdata():
    #bid=35366681030756042
    symbol=getcustomsymbol()
    for sym in symbol:
        get_day_detail(sym.bid,90)
    #price = db.session.execute("SELECT edate FROM price where bid=%i and edate not in (select edate from Pricetiny where bid=%i ) order by edate desc limit 100" %(bid,bid))
    #for pr in price:
    #    get_day_tinydetail(bid,pr.edate.strftime("%Y%m%d"))

    return redirect(url_for('main'))

@updateroute.route("/dailyTrade")###
def dailyTrade():
    today=datetime.now().strftime("%Y-%m-%d")
    sym = getcustomsymbol()
    for item in sym:
        try:
            #get_dayprice(item.bid,today)
            get_tinyPrice(item.bid,today)
            addDowndata(item.bid,today.strftime("%m/%d/%Y"))
            print("dailyTrade %i" %item.bid)
        except Exception as e:
            time.sleep(5)
            addErrors(Errors(code=109,edate=datetime.now(),body=str(e)))
            
@updateroute.route("/getAllPrice")#
def getAllPrice():
    sym = Symbole_Loadbid()
    for item in sym:
        print("getAllPrie %i" %item.bid)
        get_day_detail(item.bid,255)
        
@updateroute.route("/analyze")
def analyzeprice():
    #analyzeData(32845891587040106)
    #return
    sym = Symbole_LoadpriceNull()
    for item in sym:
        analyzeData(item.bid)
    return render_template('error/404.html'), 404
        
@updateroute.route("/ru")###
def repairUpdate():   
    today=datetime.now()
    #today= today - timedelta(days=1)
    for i in range(1, 610):
        loopdate = today - timedelta(days=1)
        if(loopdate.weekday()==4):
            loopdate = loopdate-timedelta(days=2)
        if(loopdate.weekday()==3):
            loopdate = loopdate-timedelta(days=1)
        print(loopdate)
        if IsHoliDay(loopdate.strftime("%Y%m%d")):
            today=loopdate
            continue
        sym = Symbole_Load()
        #sym = getcustomsymbol()
        for item in sym:
            try:
                get_day_tinydetail(item.bid,loopdate.strftime("%Y%m%d"))
                addDowndata(item.bid,loopdate.strftime("%m/%d/%Y"))
            except Exception as e:
                time.sleep(5)
                addErrors(Errors(code=106,edate=datetime.now(),body=str(e)))
        today=loopdate
    return redirect(url_for('main'))

@updateroute.route("/addjome")###
def addHd():   
    today=datetime.now()
    today=today + timedelta(days=1500)
    for i in range(1, 2500):
        loopdate = today - timedelta(days=1)
        if(loopdate.weekday()==4):
            addHoliday(loopdate)
        if(loopdate.weekday()==3):
            addHoliday(loopdate)
       
        today=loopdate
    return redirect(url_for('main'))
