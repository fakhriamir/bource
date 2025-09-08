#from flask import Flask
#from flask_sqlalchemy import SQLAlchemy
#from flask_bcrypt import Bcrypt
#from os import getenv
#from flask_login import LoginManager
from sqlalchemy.inspection import inspect
from sqlalchemy import Sequence,or_,types
from sqlalchemy.dialects.mysql.base import MSBinary
from dbConf import db
from flask_login import UserMixin
import uuid
from Tools.tools import *
from Tools.converter import *
from Model.pndata import *

class Symbols(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('Symbols_id_seq'), primary_key=True)
    uid=db.Column("uid",GUID(), primary_key=True, default=str(uuid.uuid4()))
    #uid=db.Column("uid",GUID(), primary_key=True, default=str(uuid_generate_v4()))
    bid = db.Column("bid", db.BigInteger)
    code = db.Column("code", db.String(64))
    symbol = db.Column("symbol", db.String(64))
    name = db.Column("name", db.String(64))
    first_price = db.Column("first_price", db.BigInteger)
    close_price = db.Column("close_price", db.BigInteger)
    last_price = db.Column("last_price", db.BigInteger)
    count = db.Column("count", db.BigInteger)
    volume = db.Column("volume", db.BigInteger)
    value = db.Column("value", db.BigInteger)
    min_traded_price = db.Column("min_traded_price", db.BigInteger)
    max_treaded_price = db.Column("max_treaded_price", db.BigInteger)
    yesterday_price = db.Column("yesterday_price", db.BigInteger)
    eps = db.Column("eps", db.String(64))
    base_volume = db.Column("base_volume", db.BigInteger)
    c2 = db.Column("c2", db.String(64))
    table_id = db.Column("table_id", db.Integer)
    group_id = db.Column("group_id", db.String(64))
    max_allowed_price = db.Column("max_allowed_price", db.BigInteger)
    min_allowed_price = db.Column("min_allowed_price", db.BigInteger)
    type_of_symbol = db.Column("type_of_symbol", db.Integer)
    all_count_of_symbol = db.Column("all_count_of_symbol", db.BigInteger)
    exchange= db.Column("exchange", db.Integer)
    symbolekey= db.Column("symbolekey", db.Integer)
    disable=db.Column("disable", db.Integer,default=0)
    #db.ForeignKey('users.id')	nullable=False		default=datetime.utcnow		lazy=True
    #Foreign Fields
    db.Index('addSymbols',bid)
    db.Index('symbols_uid',uid)
    #db.Index('uid',bid)
    
    def serialize(self):
        d = Serializer.serialize(self)
        return d
    #update public.symbols set uid=uuid_generate_v4()
class Symbolqueue(db.Model):
    # Fields
    id = db.Column(db.Integer, Sequence('Symbolqueue_id_seq'), primary_key=True)
    bid = db.Column( db.BigInteger)
    edate = db.Column("edate", db.Date)
    bcnt = db.Column(db.Integer)
    bvol = db.Column(db.Integer)#حجم
    bfee = db.Column(db.Integer)
    scnt = db.Column(db.Integer)
    svol = db.Column(db.Integer)
    sfee = db.Column(db.Integer)
    
class Exchange(db.Model):
    id = db.Column("id", db.Integer, Sequence('Exchange_id_seq'), primary_key=True)
    name = db.Column("name", db.String(64))
class Symbolekey(db.Model):
    id = db.Column("id", db.Integer, Sequence('Symbolekey_id_seq'), primary_key=True)
    name = db.Column("name", db.String(64))
    byep= db.Column("byep", db.Float)
    salep= db.Column("salep", db.Float)
class Shakhes(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('Shakhes_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    code = db.Column("code", db.String(64))
    name = db.Column("name", db.String(64))
class Shakhesnum(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('Shakhesnum_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.Date)
    num = db.Column("num",db.Float)

    db.Index('addShakhesnum',bid,edate)
class Symbolestate(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('Symbols_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.Date)
    time = db.Column("time", db.Integer)
    type = db.Column("type", db.String(3))
    
    db.Index('addSymbolestate',bid,edate,time)
def getSymbolKeyfromID(id):
    db.session.query(Symbolekey.name).filter(Symbolekey.id==id).scalar()

def getSymbolFromUID(uid):
    return Symbols.query.filter_by(uid=uid).first()
    # return db.session.execute("SELECT uid,  bid,  code,  symbol from symbols where uid=:uid",{"uid":uid}).first()
 

def getsyminfofull(uid):
    return db.session.execute("SELECT public.symbols.uid,  public.symbols.bid,  public.symbols.code,  public.symbols.symbol,  public.symbols.name,  public.groups.name as gname,  public.exchange.name as ename,  public.symbols.eps,  public.symboletable.name as tname,  public.symboletype.name as typename,  public.symboletype.detail as typedetail,  public.symbolekey.name as kname,  (SELECT   max(closep) FROM public.price where public.price.bid=public.symbols.bid) as maxp,    (SELECT   min(closep) FROM public.price where public.price.bid=public.symbols.bid) as minp,      (SELECT   avg(closep) FROM public.price where public.price.bid=public.symbols.bid) as avgp FROM   public.symbols   INNER JOIN public.exchange ON (public.symbols.exchange = public.exchange.id)   INNER JOIN public.groups ON (public.symbols.group_id = public.groups.gid)   INNER JOIN public.symboletable ON (public.symbols.table_id = public.symboletable.id)  INNER JOIN public.symboletype ON (public.symbols.type_of_symbol = public.symboletype.id)  INNER JOIN public.symbolekey ON (public.symbols.symbolekey = public.symbolekey.id) where public.symbols.uid=:uid",{"uid":uid}).first()
    
def getExchangefromID(id):
    return db.session.query(Exchange.name).filter(Exchange.id==id).scalar()
    '''if(id==1):
        return "بورس تهران"
    else:
        return "فرابورس"'''
def getBidFromSym(searchstr):
    search = "%{}%".format(searchstr)
    item = db.session.query(Symbols.bid).filter(or_(Symbols.name.like(search),Symbols.symbol.like(search))).first()
    if item:
        return item[0]
    else:
        return None

def getBidSymbole(str):
    return db.session.query(Symbols.bid).filter(Symbols.Symbol==str).first()

def getBidFromcode(code):
    return db.session.query(Symbols.bid).filter(Symbols.code==code).scalar()


def cd_getsymdata(searchstr):
    e = Symbols.query.filter_by(symbol=searchstr).first()
    if e:
        return '{"description":"%s","full_name":"%s","has_intraday":true,"has_no_volume":false,"minmov":1,"minmov2":0,"name":"%s","pointvalue":1,"pricescale":100,"session":"0830-1230:71234;7","ticker":"%s","timezone":"Asia/Tehran","exchange":"%s","has_daily":true,"type":"%s","id":"%s"}' %(e.name,e.name,e.name,e.code,getExchangefromID(e.exchange),getSymbolKeyfromID(e.symbolekey),e.code)

def Symbole_Load(bid):
    return Symbols.query.get(int(bid))

def Symbole_Load():
    return Symbols.query.all()

def SymboleName():
    return db.session.query(Symbols.symbol).all()

def Shakhes_Load():
    return Shakhes.query.all()
def Shakhes_Data(inid):
    row = Shakhes.query.filter_by(id=inid).first()
    chart=pd_getShaghesNum(row.bid)#Shakhesnum.query.filter_by(bid=row.bid).order_by(Shakhesnum.edate.desc()).limit(200)
    return row,chart

def getcustomsymbol():
    return db.session.execute("SELECT bid FROM public.symbols where type_of_symbol in(300,303,309,313,305,308,400,403,404,383)")

def UpdatesymbolYa():
    db.session.execute("update public.symbols ")

def Symbole_Loadbid():
    return db.session.query(Symbols.bid).all()

def Symbole_LoadpriceNull():
    return db.session.execute("SELECT bid FROM public.price where pn is null group by bid")


def viewSymbole():
    return Symbols.query.all()

def DisableAllSimbole():
    db.session.query(Symbols).update({"disable": 1})
    db.session.commit()
    
def Symbole_Search(searchstr):    
    search = "%{}%".format(searchstr)
    return db.session.query(Symbols.uid,Symbols.name,Symbols.symbol).filter(or_(Symbols.name.like(search),Symbols.symbol.like(search))).order_by(Symbols.all_count_of_symbol.desc()).limit(5)

def addSymbolestate(Symbolestate):
    exist = Symbolestate.query.filter_by(bid=Symbolestate.bid,edate=Symbolestate.edate,time=Symbolestate.time).first()
    if not exist:
        db.session.add(Symbolestate)
        db.session.commit()
def addShakhesnum(Shakhesnum):
    exist = Shakhesnum.query.filter_by(bid=Shakhesnum.bid,edate=Shakhesnum.edate).first()
    if not exist:
        db.session.add(Shakhesnum)
        db.session.commit()
def addSymbolqueue(Symbolqueue):
    db.session.add(Symbolqueue)
    db.session.commit()
def getShakhesData():
    ot=""
    sh = Shakhes.query.all()
    for item in sh:
        shn=Shakhesnum.query.filter_by(bid=item.bid).order_by(Shakhesnum.edate.desc()).limit(1)
        for itemch in shn:
            ot+="<div><span id='%i'>%s (%s)</span>-%i</div>" %(item.bid,item.name,gregorian_to_jalali_int(date_str_to_int(itemch.edate,"-")),int(itemch.num))
    return ot

"""
def __repr__(self):
	return ''.join([
		'Code: ', self.code, '\r\n',
		'Symbole: ', self.symbol, '\r\n', 'Name: ', self.name
	])"""