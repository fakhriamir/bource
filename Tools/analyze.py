from Model import *
from Model.price import *
from Model.other import *
from Tools.candlestick import *
from Tools.harmonic import *
from Tools.indicators.indicators import *
import pandas as pd 

def eventsData1():#کد به کد دوم
    #SELECT * FROM public.downdata f where not exists (select 1 from events where f.bid=bid and f.edate=edate)
    for row in eventdownload():
        print("%i--%s" %(row.bid,row.edate))
        cnt,data=pricetinycheckfunc(row.bid,row.edate)
        addEventanalyze(Eventanalyze(bid=row.bid,edate=row.edate,type=1))
        if cnt<10:
            continue
        ok=False
        for item in data:
            if ok:
                break
            if item.count>10:# and item.count>(cnt*.2):
                ok=False
                oldv=0 
                oldp=0 
                cnt=0
                for chk in getpricetinyorder(row.bid,row.edate): 
                    if ok:
                        break
                    if(chk.vol==oldv and chk.price==oldp):
                        cnt=cnt+1
                    else:
                        if cnt>10:
                            ok=True
                        oldv=chk.vol
                        oldp=chk.price
                        cnt=0
                if ok:
                    lp = buyerdatacheck(row.bid,row.edate)
                    ev = Events(bid=row.bid,edate=row.edate)
                    if lp==None:
                        ev.type=1
                    elif ((lp.lbvo>lp.pbvo) and (lp.psvo>lp.lsvo)):#حقیقی به حقوقی
                        ev.type=2
                    else:
                        ev.type=3
                    addEvents(ev)


def eventsData():#کد به کد اول
    #SELECT * FROM public.downdata f where not exists (select 1 from events where f.bid=bid and f.edate=edate)
    for row in eventdownload():
        cnt,data=pricetinycheck(row.bid,row.edate)
        print("%i--%s" %(row.bid,row.edate))
        if cnt<100:
            continue
        for item in data:
            if item.count>(cnt*.1):
                lp = buyerdatacheck(row.bid,row.edate)
                ev = Events(bid=row.bid,edate=row.edate)
                if ((lp.lbvo>lp.pbvo) and (lp.psvo>lp.lsvo)):#حقیقی به حقوقی
                    ev.type=1
                else:
                    ev.type=2
                addEvents(ev)

def harmonicdetect(bid):
    harmonicAnalyze(bid)
def candeldetect(bid):

    #result,cnt = getPriceCandle(bid)
    #print(result)
    #print("row count %i" %cnt)
    #if(cnt<=3):
    #    return
    #print("after")
    #df = pd.DataFrame(columns=['time','open','high','low','close'])
    #for item in result:
    #    df = df.append({'time': item.time,'open': item.open,'high': item.high,'low': item.low,'close': item.close}, ignore_index=True)
    #print("22")
    df = pd_getPrice(bid)
    if(len(df)<=3):
        return
    df['time'] = pd.to_datetime(df['time'], format='%Y-%m-%d %H:%M:%S.%f')
    df = df.set_index(df['time'])
    
    xf = inverted_hammer(df, target='res')
    addAnalyzeFromPanda(xf,bid,1)
    xf = doji_star(df, target='res')
    addAnalyzeFromPanda(xf,bid,2)
    xf = bearish_harami(df, target='res')
    addAnalyzeFromPanda(xf,bid,3)
    xf = bullish_harami(df, target='res')
    addAnalyzeFromPanda(xf,bid,4)
    xf = dark_cloud_cover(df, target='res')
    addAnalyzeFromPanda(xf,bid,5)
    xf = doji(df, target='res')
    addAnalyzeFromPanda(xf,bid,6)
    xf = dragonfly_doji(df, target='res') 
    addAnalyzeFromPanda(xf,bid,7)
    xf = hanging_man(df, target='res')
    addAnalyzeFromPanda(xf,bid,8)
    xf = gravestone_doji(df, target='res')
    addAnalyzeFromPanda(xf,bid,9)
    xf = bearish_engulfing(df, target='res')
    addAnalyzeFromPanda(xf,bid,10)
    xf = bullish_engulfing(df, target='res')
    addAnalyzeFromPanda(xf,bid,11)
    xf = hammer(df, target='res')
    addAnalyzeFromPanda(xf,bid,12) 
    xf = morning_star(df, target='res')
    addAnalyzeFromPanda(xf,bid,13) 
    xf = morning_star_doji(df, target='res')
    addAnalyzeFromPanda(xf,bid,14) 
    xf = piercing_pattern(df, target='res')
    addAnalyzeFromPanda(xf,bid,15) 
    xf = rain_drop(df, target='res')
    addAnalyzeFromPanda(xf,bid,16) 
    xf = rain_drop_doji(df, target='res')
    addAnalyzeFromPanda(xf,bid,17) 
    xf = star(df, target='res')
    addAnalyzeFromPanda(xf,bid,18) 
    xf = shooting_star(df, target='res')
    addAnalyzeFromPanda(xf,bid,19) 

    
    # candles_df = candlestick.(candles_df)
    # candles_df = candlestick.(candles_df)
    # candles_df = candlestick.(candles_df)
    # candles_df = candlestick.(candles_df)
    # candles_df = candlestick.(candles_df)
    
def addAnalyzeFromPanda(df,bid,type):
    for index, row in df.iterrows():
        if(row['res']==True):
            an = Analyze(edate=row['time'],bid=bid,type=type)
            addAnalyze(an)

def analyzeData(bid):
    price,cnt = getPriceSorted(bid)
    print(bid)
    """for i in range(cnt-1):
        if(i==0) or (i==cnt-1):
            continue
        #ecp1=price[i].closep>price[(i-1)].closep
        #print("%i - %i- %i" %(price[i].closep,price[(i-1)].closep,price[(i+1)].closep))
        #print(ecp1)
        if price[i].closep>price[(i-1)].closep and price[i].closep>price[(i+1)].closep:
            print("1 %i" %price[i].id)
            setPriceFlag(price[i].id)
        elif (price[i].closep<price[(i-1)].closep and price[i].closep<price[(i+1)].closep):
            print("2 %i" %price[i].id)
            setPriceFlag(price[i].id)
    """
    #چک کردن درصد اختلاف
    #price,cnt = getPricecheck(bid)
    
    for i in range(cnt):
        #print("%i ---- %i" %(i,cnt))
        if(i==0):
            setPricenbp(price[i].id,0)
            #setPricenbp(price[i].id,getPercentageDiff(price[i].closep,price[(i+1)].closep))
        #elif (i==(cnt-1)):
            
        #    setPricenbp(price[i].id,getPercentageDiff(price[i-1].closep,price[i].closep))
        else:
            if price[i].pn == None:
                setPricenbp(price[i].id,getPercentageDiff(price[i-1].closep,price[i].closep))

    #zz = ZigZag(price)
    #for r in zz:
    #    if(r!=0)