from sqlalchemy.inspection import inspect
from sqlalchemy import Sequence
from dbConf import db
#from flask_login import UserMixin
from Tools.tools import *
from Model.symbols import *
from Model.other import *
from Model.pndata import *
#ALTER TABLE `bource`.`price` ADD INDEX `add` (`bid` ASC, `edate` ASC);
#ALTER TABLE `bource`.`Pricetiny` ADD INDEX `add` (`bid` ASC, `edate` ASC, `ord` ASC);
#ALTER TABLE `bource`.`buyer` ADD INDEX `add` (`bid` ASC, `edate` ASC);
class Priceday(db.Model):
    id = db.Column("id", db.Integer, Sequence('Priceday_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.Date)
    time=db.Column("time", db.Time)
    highp=db.Column("highp", db.BigInteger)
    lowp=db.Column("lowp", db.BigInteger)
    openp=db.Column("openp", db.BigInteger)#تعداد معاملات
    closep=db.Column("closep", db.BigInteger) #پایانی
    volume=db.Column("volume", db.BigInteger)#حجم معاملات

    db.Index('addPriceday',bid, edate,time)
class Pricemin(db.Model):
    id = db.Column(db.Integer, Sequence('Pricemin_id_seq'), primary_key=True)
    bid = db.Column( db.BigInteger)
    min =db.Column(db.Integer)
    dt=db.Column(db.JSON)

'''
class Pricemin(db.Model):
    id = db.Column("id", db.Integer, Sequence('Pricemin_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    dt=db.Column("dt", db.Float)
    edate = db.Column("edate", db.Date)
    time=db.Column("time", db.Time)
    highp=db.Column("highp", db.BigInteger)
    lowp=db.Column("lowp", db.BigInteger)
    openp=db.Column("openp", db.BigInteger)#تعداد معاملات
    closep=db.Column("closep", db.BigInteger) #پایانی
    volume=db.Column("volume", db.BigInteger)#حجم معاملات

    db.Index('addPricemin',bid, edate,time)
'''
class Pricetiny(db.Model):
    # Fields db.Identity(start=1, cycle=True),
    id = db.Column(db.Integer, Sequence('pricetiny_id_seq'), primary_key=True)
    bid = db.Column(db.BigInteger)
    edate = db.Column(db.Date)
    dt=db.Column(db.JSON)
    #ptime = db.Column("ptime", db.Time)
    #vol = db.Column("vol", db.BigInteger)
    #price = db.Column("price", db.BigInteger)
    #ord = db.Column("ord", db.Integer)
   
    db.Index('addPricetiny',bid, edate)
    def tostr(self):
        d = Serializer.serialize(self)
        return d

class Pricetinycheck(db.Model):
    # Fields db.Identity(start=1, cycle=True),
    id = db.Column(db.Integer, Sequence('Pricetinycheck_id_seq'), primary_key=True)
    ptime = db.Column("ptime", db.Time)
    vol = db.Column("vol", db.BigInteger)
    price = db.Column("price", db.BigInteger)
    ord = db.Column("ord", db.Integer)
    
    db.Index('addPricetinycheck',ord)

class Price(db.Model):
    # Fields =item[1],=item[2],=item[3],=item[4],=item[5],=item[6],=item[7],=item[8],=item[9])
    id = db.Column("id", db.Integer, Sequence('Price_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.Date)
    maxp=db.Column("maxp", db.Integer)#بیشترین قیمت
    minp=db.Column("minp", db.Integer)#کمترین قیمن
    closep=db.Column("closep", db.Integer) #پایانی
    lastp=db.Column("lastp", db.Integer) #آخرین معامله
    firstp=db.Column("firstp", db.Integer) #اولین
    yesterdayp=db.Column("yesterdayp", db.Integer) #دیروز
    value=db.Column("value", db.BigInteger)#ارزش معاملات
    volume=db.Column("volume", db.BigInteger)#حجم معاملات
    count=db.Column("count", db.BigInteger)#تعداد معاملات
    maxtradedp=db.Column("maxtradedp", db.Integer)#بالاترین قیمت
    mintradedp=db.Column("mintradedp", db.Integer)#پایینترین قیمت
    c1=db.Column("c1", db.Integer)
    c2date=db.Column("c2date", db.Integer)
    c3=db.Column("c3", db.Integer)
    swing=db.Column("swing", db.Integer)
    pn=db.Column("pn", db.Float)
    #pb=db.Column("pb", db.Float)

    db.Index('addPrice',bid, edate)
    
    #def __len__(self):
    #    return self._data_len
    
    def toStri(self):
        d = Serializer.serialize(self)
        return d

class Buyer(db.Model):
    id = db.Column("id", db.Integer, Sequence('Buyer_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.Date)
    lbc =db.Column("lbc", db.Integer)
    lbvo =db.Column("lbvo", db.BigInteger)
    lbva =db.Column("lbva", db.BigInteger)
    lbavg =db.Column("lbavg", db.Integer)
    pbc =db.Column("pbc", db.Integer)
    pbvo =db.Column("pbvo", db.BigInteger)
    pbva =db.Column("pbva", db.BigInteger)
    pbavg =db.Column("pbavg", db.Integer)
    lsc =db.Column("lsc", db.Integer)
    lsvo =db.Column("lsvo", db.BigInteger)
    lsva =db.Column("lsva", db.BigInteger)
    lsavg =db.Column("lsavg", db.Integer)
    psc =db.Column("psc", db.Integer)
    psvo =db.Column("psvo", db.BigInteger)
    psva =db.Column("psva", db.BigInteger)
    psavg =db.Column("psavg", db.Integer)

    db.Index('addBuyer',bid, edate)

    def tostr(self):
        d = Serializer.serialize(self)
        return d

def addPricetiny(Pricetiny):
    exist = Pricetiny.query.filter_by(bid=Pricetiny.bid,edate=Pricetiny.edate).first()
    if not exist:
        db.session.add(Pricetiny)
        db.session.commit()

def addPricetiny(Pricetiny):
    exist = Pricetiny.query.filter_by(bid=Pricetiny.bid,edate=Pricetiny.edate).first()
    if not exist:
        db.session.add(Pricetiny)
        db.session.commit()

def addPriceday(Priceday):
    exist = Priceday.query.filter_by(bid=Priceday.bid,edate=Priceday.edate,time=Priceday.time).first()
    if not exist:
        db.session.add(Priceday)
        db.session.commit()

def addPricemin(Pricemin):
    exist = Pricemin.query.filter_by(bid=Pricemin.bid,min=Pricemin.min).first()
    if not exist:
        db.session.add(Pricemin)
        db.session.commit()

def cd_get_price(sym,rfrom,rto):
    bid = getBidFromcode(sym)
    print(date_int_to_date(int(rto)))
    price = db.session.execute("SELECT edate as time,firstp as open,maxp as high, minp as low, lastp as close, volume FROM public.price where bid=%i and (edate>'%s' and edate<'%s') order by edate" %(bid,date_int_to_date_part(int(rfrom)),date_int_to_date_part(int(rto))))
    ot=""
    oo="" 
    ol="" 
    oh="" 
    oc="" 
    ov=""
    for item in price:
        if(item.high !=None and item.low!=None):
            ot+=",%i" %date_date_to_int(item.time)
            oo+=",%i" %(item.open)
            oh+=",%i" %(item.high)
            ol+=",%i" %(item.low)
            oc+=",%i" %(item.close)
            ov+=",%i" %(item.volume)

    return '{"t":[%s],"o":[%s],"h":[%s],"l":[%s],"c":[%s],"v":[%s],"s":"ok"}' %(ot[1:],oo[1:],oh[1:],ol[1:],oc[1:],ov[1:])

def cd_get_price_min(sym,rfrom,rto,res):
    bid = getBidFromcode(sym)
    cnt = db.session.execute("SELECT count(*) FROM public.pricemin where bid=%i and min=%i" %(bid,int(res))).scalar()
    if cnt!=0:
        return db.session.execute("SELECT dt FROM public.pricemin where bid=%i and min=%i" %(bid,int(res))).scalar()
    else:
        return '{"t":[],"o":[],"h":[],"l":[],"c":[],"v":[],"s":"ok"}'


def pricetinycheckfunc(bid,edate):
    db.session.execute("truncate table pricetinycheck")
    
    dt = db.session.execute("SELECT dt from pricetiny where bid=%i and edate='%s'" %(bid,edate)).scalar()
    if dt==None:
        return 0,None
    y = json.loads(str(dt).replace("'","\""))
    for item in y:
        addPricetinycheck(Pricetinycheck(ord=item[0],ptime=item[1],vol=item[2],price=item[3]))
    
    #hd = pncreatetable(bid,edate)
    
    #if hd:
    cnt = db.session.execute("SELECT count(*) from Pricetinycheck ").scalar()
    return cnt,db.session.execute("SELECT vol,price,count(*) from pricetinycheck group by vol,price order by count(*) desc")
    #else:
    #    return 0,None


def buyerdatacheck(bid,edate):
    return db.session.execute("SELECT lbvo,lsvo,pbvo,psvo FROM public.buyer where bid=%i and edate='%s'" %(bid,edate)).first()

def getpricetinyorder(bid,edate):
    return db.session.execute("SELECT vol,price from pricetinycheck order by ord")

def addPricetinycheck(pc):
    #print(Price)
    #exist = Pricetinycheck.query.filter_by(ord=pc.ord).first()
    #if not exist:
    db.session.add(pc)
    db.session.commit()

def addPrice(Price):
    #print(Price)
    exist = Price.query.filter_by(bid=Price.bid,edate=Price.edate).first()
    if exist:
          exist.maxp=Price.maxp
          exist.minp=Price.minp
          exist.closep=Price.closep
          exist.lastp=Price.lastp
          exist.firstp=Price.firstp
          exist.yesterdayp=Price.yesterdayp
          exist.value=Price.value
          exist.volume=Price.volume
          exist.count=Price.count
          db.session.commit()
              
    else:
        db.session.add(Price)
        db.session.commit()

def getPriceCandle(bid):
    pcan = db.session.execute("SELECT edate as time,firstp as open,maxp as high, minp as low, lastp as close, volume FROM public.price where bid=%i order by edate" %bid)
    p = Price.query.filter_by(bid=bid)
    return pcan,p.count() 

def getPriceminbid(res):
    return db.session.execute("select bid,code from symbols where bid not in (SELECT bid FROM public.pricemin where min=%i group by bid)" %res)
def checkBuyer(bid,edate):
    exist = Symbolestate.query.filter_by(bid=bid,edate=convertToDate(edate)).first()
    if not exist:
        exist = Downdata.query.filter_by(bid=bid,edate=convertToDate(edate)).first()
        if not exist:
            return True
        else:
            return False
    else:
        return False

def addBuyer(Buyer):
    exist = Buyer.query.filter_by(bid=Buyer.bid,edate=Buyer.edate).first()
    if not exist:
        db.session.add(Buyer)
    else:
        exist.lbc =Buyer.lbc
        exist.lbvo =Buyer.lbvo
        exist.lbva =Buyer.lbva
        exist.lbavg =Buyer.lbavg
        exist.pbc =Buyer.pbc
        exist.pbvo =Buyer.pbvo
        exist.pbva =Buyer.pbva
        exist.pbavg =Buyer.pbavg
        exist.lsc =Buyer.lsc
        exist.lsvo =Buyer.lsvo
        exist.lsva =Buyer.lsva
        exist.lsavg =Buyer.lsavg
        exist.psc =Buyer.psc
        exist.psvo =Buyer.psvo
        exist.psva =Buyer.psva
        exist.psavg =Buyer.psavg
        db.session.add(exist)    
    db.session.commit()

def getPriceSorted(id):
    p = Price.query.filter_by(bid=id).order_by(Price.edate)
    return p,p.count()

def getPricecheck(id):
    #db.session.execute('SELECT bid,edate FROM price where (bid,edate) not in (select bid,edate from buyer) order by edate desc')
    p = Price.query.filter_by(bid=id,check=1).order_by(Price.edate)
    return p,p.count()

def setPriceFlag(id):
    #print(id) 
    p = db.session.query(Price).filter_by(id=id).first()
    p.check=1
    db.session.commit()

def setPricenbp(id,pn):
    #print("%i - %r - %r" %(id,ipn,ipb))
    #db.session.execute("update price set pn=%i where id=%i" %(pn,id))
  
    p = db.session.query(Price).filter_by(id=id).first()
    if p:
        p.pn=pn
        #p.pb=pb
        db.session.commit()
    else:
        print("id not exist %i" %id)
    db.session.close()

def getSymbolePrice(bid,sort=0):
    #myid= db.session.query(Symbols.bid).filter_by(uid=uid).first()
    if sort==0:    
        return Price.query.filter_by(bid=bid).order_by(Price.edate.desc())
    else:
        return Price.query.filter_by(bid=bid).order_by(Price.edate)

def getTodayPrice(bid):
    #myid= db.session.query(Symbols.bid).filter_by(uid=uid).first()
    return Price.query.filter_by(bid=bid).order_by(Price.edate.desc()).first()


def createPartitioning(bid):
    pd_create_pricetiny_partition(bid)
    #try:
    
    #print(i)
    #print(bid)
    #comm  ="CREATE TABLE IF NOT EXISTS public.pricetiny_%i PARTITION OF public.pricetiny FOR VALUES FROM (%i) TO (%i)" %(bid,bid,(bid+1))
    #db.session.execute(comm)
    #except:
    #    print(bid)
"""
def __repr__(self):
	return ''.join([
		'Code: ', self.code, '\r\n',
		'Symbole: ', self.symbol, '\r\n', 'Name: ', self.name
	])"""


def pricetinyold():
    data =  db.session.execute("SELECT bid,edate FROM public.pricetiny_old group by bid,edate")
    for row in data:
        tiny=db.session.execute("SELECT ptime,vol,price,ord FROM public.pricetiny_old where bid=%i and edate='%s'" %(row.bid,row.edate))
        market=""
        for item in tiny:
            market=market+',["%i","%s","%i","%i"]' %(item.ord,item.ptime,item.vol,item.price)
        
        pt = Pricetiny(bid=row.bid,edate=row.edate,dt="[%s]" %market[1:])
        addPricetiny(pt)
        db.session.execute("delete from public.pricetiny_old where bid=%i and edate='%s'" %(row.bid,row.edate))
