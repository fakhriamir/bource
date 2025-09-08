#from flask import Flask
#from flask_sqlalchemy import SQLAlchemy
#from flask_bcrypt import Bcrypt
#from os import getenv
from dbConf import db
from sqlalchemy.inspection import inspect
from sqlalchemy import Sequence

from sqlalchemy import types
from sqlalchemy.dialects.mysql.base import MSBinary
#from dbConf import db,login_manager
from flask_login import UserMixin
from Tools.tools import *

from Model.symbols import *
# type 1 سرمایه
# type 2 سود
class Shares(db.Model):
    # Fields
    id = db.Column("id", db.Integer, Sequence('Shares_id_seq'), primary_key=True)
    bid = db.Column("bid", db.BigInteger)
    edate = db.Column("edate", db.Date)
    #pdate = db.Column("pdate", db.String(10))
    old = db.Column("old", db.BigInteger)
    new = db.Column("new", db.BigInteger)
    type = db.Column("type", db.SmallInteger)
    
    db.Index('addShares',bid, edate)
    
    def tostr(self):
        d = Serializer.serialize(self)
        return d
def addShareCheck(share):
    exist = Shares.query.filter_by(bid=share.bid,edate=share.edate).first()
    if not exist:
        db.session.add(share)
        db.session.commit()

def cd_get_Share_marks(symbol,rfrom,rto,resolution):
    bid = getBidFromcode(symbol)
    share = db.session.execute("SELECT id,edate,old,new,type FROM public.shares where bid=%i and (edate>'%s' and edate<'%s') order by edate" %(bid,date_int_to_date(int(rfrom)),date_int_to_date(int(rto))))
    oc=""
    oi="" 
    ol="" 
    olf="" 
    om="" 
    otext=""
    otime=""
    for item in share:
        color="blue"
        lable="افزایش سرمایه"
        if item.type==2:
            color="green"
            lable="پرداخت سود"
        oc+=",\"%s\"" %(color)
        oi+=",\"share_%i\"" %(item.id)
        ol+=",\"%s\"" %(lable)
        olf=",\"black\""
        om=",9"
        otext=",\"<h3>%s</h3><h4>تاریخ:%s <br>مقدار:%i</h4>\"" %(lable,gregorian_to_jalali_int(date_str_to_int(item.edate,"-")),item.new) 
        otime=",%i" %date_date_to_int(item.edate)
    return '{"color":[%s],"id":[%s],"label":[%s],"labelFontColor":[%s],"minSize":[%s],"text":[%s],"time":[%s]}' %(oc[1:],oi[1:],ol[1:],olf[1:],om[1:],otext[1:],otime[1:])
   

"""
def __repr__(self):
	return ''.join([
		'Code: ', self.code, '\r\n',
		'Symbole: ', self.symbol, '\r\n', 'Name: ', self.name
	])"""


