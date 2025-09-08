import re,json

#from sqlalchemy.dialects.mysql.base import MSBinary
from dbConf import db
from flask_login import UserMixin
from sqlalchemy import Sequence, types,cast,func
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.inspection import inspect
from Tools.tools import *
from Tools.converter import *
from Model.symbols import *
from termcolor import colored

class binfo(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('binfo_id_seq'), primary_key=True)
    cntnegly= db.Column(db.Integer)
    cntposly= db.Column(db.Integer)
    cntopenly= db.Column(db.Integer)
    cntclosely= db.Column(db.Integer)
    highply= db.Column(db.Integer)
    lowply= db.Column(db.Integer)

    cntneglm= db.Column(db.Integer)
    cntposlm= db.Column(db.Integer)
    cntopenlm= db.Column(db.Integer)
    cntcloselm= db.Column(db.Integer)
    highplm= db.Column(db.Integer)
    lowplm= db.Column(db.Integer)

    cntneglw= db.Column(db.Integer)
    cntposlw= db.Column(db.Integer)
    cntopenlw= db.Column(db.Integer)
    cntcloselw= db.Column(db.Integer)
    highplw= db.Column(db.Integer)
    lowplw= db.Column(db.Integer)

    firstOpenDate=db.Column(db.DateTime)


class Codal(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('codal_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.DateTime)
    tracingno=db.Column("tracingno", db.BigInteger)
    companyname = db.Column("companyname", db.String(512))
    symbol = db.Column("symbol", db.String(128))
    title = db.Column("title", db.String(2048))
    lettercode = db.Column("lettercode", db.String(64))
    publishdatetime= db.Column("publishdatetime", db.String(64))
    url=db.Column("url", db.String(1024))
    attachmenturl=db.Column("attachmenturl", db.String(1024))
    pdfurl=db.Column("pdfurl", db.String(1024))
    excelurl=db.Column("excelurl", db.String(1024))
    xbrlurl=db.Column("xbrlurl", db.String(1024))

    db.Index('addCodal',"bid",tracingno)
    #db.Index('Codaltrack',"bid",tracingno)

class Analyze(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('analyze_id_seq'), primary_key=True)
    type = db.Column("type", db.Integer)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.DateTime)
    val = db.Column("val", db.DateTime)
    val1 = db.Column("val1", db.DateTime)
    val2 = db.Column("val2", db.DateTime)
    val3 = db.Column("val3", db.DateTime)
    val4 = db.Column("val4", db.DateTime)

    db.Index('addAnalyze',bid,"type")

class Suggestion(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('suggestion_id_seq'), primary_key=True)
    type = db.Column("type", db.Integer)
    edate = db.Column("edate", db.DateTime)
    usersid = db.Column("usersid", db.Integer)
    title = db.Column("title", db.String(1024))
    text = db.Column("text", db.String(6144))
    disable= db.Column("disable", db.Integer)

class Suggestionvote(db.Model):
    id = db.Column("id", db.Integer, Sequence('Suggestionvote_id_seq'), primary_key=True)
    sid= db.Column("sid", db.Integer) 
    usersid= db.Column("usersid", db.Integer)   
    vote = db.Column("vote", db.Integer)
    
    
    db.Index('checkSuggestionvote',sid,usersid)

class Holiday(db.Model):
    id = db.Column("id", db.Integer, Sequence('Holiday_id_seq'), primary_key=True)
    edate = db.Column("edate", db.DateTime)
    
    
    db.Index('Holiday_date',edate)

class Suggestioncomm(db.Model):
    id = db.Column("id", db.Integer, Sequence('Suggestioncomm_id_seq'), primary_key=True)
    sid= db.Column("sid", db.Integer) 
    usersid= db.Column("usersid", db.Integer)   
    text = db.Column("text", db.String(2048))
    
    db.Index('viewSuggestioncomm',sid)

class Downdata(db.Model):
    id = db.Column("id", db.Integer, Sequence('downdata_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.DateTime)
   
    db.Index('adddowndata',bid,edate)

class Events(db.Model):
    id = db.Column(db.Integer, Sequence('events_id_seq'), primary_key=True)
    bid = db.Column(db.BigInteger)
    edate = db.Column(db.DateTime)
    type = db.Column(db.Integer)
    
    db.Index('addevents',bid,edate,type)


class Eventtype(db.Model):
    id = db.Column(db.Integer, Sequence('eventtype_id_seq'), primary_key=True)
    name = db.Column(db.String(32))
    type= db.Column(db.Integer)

class Predict(db.Model):
    id = db.Column(db.Integer, Sequence('Predict_id_seq'), primary_key=True)
    bid = db.Column(db.BigInteger)
    edate = db.Column(db.DateTime)
    price = db.Column(db.BigInteger)
    check= db.Column(db.Integer)

    db.Index('viewpredict',bid,edate)  

class Eventanalyze(db.Model): #1=code be code
    id = db.Column(db.Integer, Sequence('eventanalyze_id_seq'), primary_key=True)
    bid = db.Column(db.BigInteger)
    edate = db.Column(db.DateTime)
    type = db.Column(db.Integer)
    
    db.Index('addeventanalyze',bid,edate,type)  
class Errors(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('Errors_id_seq'), primary_key=True)
    edate = db.Column("edate", db.DateTime)
    body = db.Column("body", db.String(2048))
    code=db.Column("code", db.SmallInteger, primary_key=True)
   
    def tostr(self):
        d = Serializer.serialize(self)
        return d
def addClass(pr):
    db.session.add(pr)
    db.session.commit()
def addErrors(Errors):
    db.session.add(Errors)
    db.session.commit()
    print(colored(Errors.body, 'red'))    

def addDowndata(id,date):
    downdata = Downdata(bid=id,edate= date)
    db.session.add(downdata)
    db.session.commit()

def addHoliday(date):    
    exist = Holiday.query.filter_by(edate=date).first()
    if not exist: 
        hd = Holiday(edate= date)
        db.session.add(hd)
        db.session.commit()

def checkPredictExist(bid,edate):    
    exist = Predict.query.filter_by(bid=bid,edate=edate).first()
    if exist: 
        return True
    return False


def addSuggestion(su):
    db.session.add(su)
    db.session.commit()

def IsHoliDay(edate):
    #hd = Holiday(edate=edate)   
    exist = Holiday.query.filter_by(edate=convertToDate(edate)).first()
    if exist:
        return True
    return False

def checkusersuggestion(id,uid):
    exist = Suggestionvote.query.filter_by(id=id,usersid=uid).first()
    if exist:
        return True
    return False

def AddSuggestionvote(sv):
    db.session.add(sv)
    db.session.commit()

def addAnalyze(Analyze):
    exist = Analyze.query.filter_by(bid=Analyze.bid,edate=Analyze.edate,type=Analyze.type).first()
    if not exist:        
        #db.session.execute("INSERT INTO public.analyze VALUES (%i,%i,%s,'%s')" %(Analyze.type,Analyze.bid,Analyze.edate,Analyze.val))
        db.session.add(Analyze)
        db.session.commit()

def addCodal(Codal):
    exist = Codal.query.filter_by(bid=Codal.bid,tracingno=Codal.tracingno).first()
    if not exist:        
        db.session.add(Codal)
        db.session.commit()
        return 1
    else:
        return 0

def getCodalnullBID():
    return db.session.execute("SELECT * FROM public.codal where bid is null")

def updateCodalBID(id,bid):
    db.session.query(Codal).filter(Codal.id==id).update({'bid': bid})
    db.session.commit()
class Messages(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('Messages_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.DateTime)
    pdate = db.Column("pdate", db.String(32))
    title = db.Column("title", db.String(2048))
    body = db.Column("body", db.String(8192))
    
    db.Index('addMessages',bid,edate.desc())
    def tostr(self):
        d = Serializer.serialize(self)
        return d


def addMessage(Messages):
    exist = Messages.query.filter_by(title=Messages.title,body=Messages.body,bid=Messages.bid).first()
    if not exist:
        db.session.add(Messages)
        db.session.commit()

def addEvents(Events):
    exist = Events.query.filter_by(bid=Events.bid,edate=Events.edate,type=Events.type).first()
    if not exist:
        db.session.add(Events)
        db.session.commit()

def eventdownload():
    return db.session.execute('SELECT bid,edate FROM public.downdata f where not exists (select 1 from eventanalyze where f.bid=bid and f.edate=edate and type=1) group by bid,edate')
    #return db.session.execute('SELECT bid,edate FROM public.downdata  group by bid,edate')
def addEventanalyze(Eventanalyze):
    exist = Eventanalyze.query.filter_by(bid=Eventanalyze.bid,edate=Eventanalyze.edate,type=Eventanalyze.type).first()
    if not exist:
        db.session.add(Eventanalyze)
        db.session.commit()
def viewChart():
    retdata = db.session.execute('SELECT type FROM "analyze" group by type order by type')
    result = []
    for item in retdata:
        resultrow = []
        retitem = db.session.execute('SELECT "analyze".type,"analyze".bid,  "analyze".edate,  "analyze".val,  "analyze".val1,  "analyze".val2,  "analyze".val3,  "analyze".val4,  symbols.symbol,  symbols.uid FROM   "analyze"   INNER JOIN symbols ON ("analyze".bid = symbols.bid) WHERE   type = %i ORDER BY   edate DESC LIMIT 7 ' %item["type"])
        for row in retitem:
            resultrow.append({'type':row["type"],'symbol':row["symbol"],'edate':gregorian_to_jalali_int(int(row["edate"].strftime('%Y%m%d')))})
        result.append(resultrow)

    return json.dumps(result)

"""class Messagesbid(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('Messagesbid_id_seq'), primary_key=True)
    messageid = db.Column("messageid", db.Integer)
    symboleid = db.Column("symboleid", db.Integer)

def AddMessagesbid(Messagesbid):
    exist = Messagesbid.query.filter_by(messageid=Messagesbid.messageid,symboleid=Messagesbid.symboleid).first()
    if not exist:
        db.session.add(Messagesbid)
        db.session.commit()"""
