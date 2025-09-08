from flask import Flask
from sqlalchemy import Sequence
from flask_sqlalchemy import SQLAlchemy
from os import getenv
from dbConf import db
#from Tools.tools import *
from Tools.converter import *
import uuid

class Users(db.Model):
    id = db.Column("id", db.Integer, Sequence('User_id_seq'), primary_key=True)
    #uid=db.Column("uid",GUID(), primary_key=True, default=str(uuid.uuid4()))
    name = db.Column(db.String(32))
    mobile = db.Column(db.BigInteger,unique=True)
    email = db.Column(db.String(32),unique=True)
    password = db.Column(db.String(32))
    lastLogin=db.Column(db.DateTime)
    lastIP=db.Column(db.String(15))
    mobileActive=db.Column(db.Boolean,default=0)
    EmailActive=db.Column(db.Boolean,default=0)
    isBlock=db.Column(db.Boolean,default=0)
    userType =db.Column(db.Integer, default=0)

    #db.Index('addUsersuid',uid)
    db.Index('addUsers',mobile,email)
    def __init__ (self, **kwargs):
        super().__init__(**kwargs)

class Userslogin(db.Model):
    id = db.Column("id", db.Integer, Sequence('Userslogin_id_seq'), primary_key=True)
    userid =db.Column(db.Integer)
    edate=db.Column(db.DateTime)
    ip=db.Column(db.String(16))
    state=db.Column(db.Integer, default=0)

class Usersstockgroup(db.Model):
    id = db.Column("id", db.Integer, Sequence('Usersstockgroup_id_seq'), primary_key=True)
    userid =db.Column(db.Integer)
    name=db.Column(db.String(256))

class Usersstock(db.Model):
    id = db.Column("id", db.Integer, Sequence('Usersstock_id_seq'), primary_key=True)
    userid =db.Column(db.Integer)
    bid = db.Column(db.BigInteger)
    groupid=db.Column(db.Integer)
    cnt=db.Column(db.Integer)
    fee=db.Column(db.Integer)
    edate=db.Column(db.Date)
    zarar=db.Column(db.Integer)
    sood=db.Column(db.Integer)

class Userschart(db.Model):
    id = db.Column("id", db.Integer, Sequence('Userschart_id_seq'), primary_key=True)
    userid =db.Column(db.Integer)
    name=db.Column(db.String(256))
    content=db.Column(db.String(65535))
    symbol=db.Column(db.String(128))
    resolution=db.Column(db.String(16))

class Usersphoto(db.Model):
    id = db.Column("id", db.Integer, Sequence('Usersphoto_id_seq'), primary_key=True)
    userid =db.Column(db.Integer)
    image=db.Column(db.String(65535))
    cnt =db.Column(db.Integer)
    #type =db.Column(db.Integer)

def AddLoginUser(Userslogin):
    db.session.add(Userslogin)
    db.session.commit()

def addUserschart(Userschart):
    db.session.add(Userschart)
    db.session.commit()

def addUsersphoto(Usersphoto):
    db.session.add(Usersphoto)
    db.session.commit()
    return Usersphoto.id

def addUsersstock(Usersstock):
    db.session.add(Usersstock)
    db.session.commit()
    return Usersstock.id

def userAdd(users):
    db.session.add(users)
    db.session.commit()
    print("userid is %i" %users.id)
    return users.id

def getUsersChart(uid):
    return db.session.query(Userschart.content).filter(Userschart.userid==uid).scalar()

def getuserPhoto(id):
    db.session.query(Usersphoto).filter(Usersphoto.id==id).update({'cnt': Usersphoto.cnt + 1})
    db.session.commit()
    return db.session.query(Usersphoto.image).filter(Usersphoto.id==id).scalar()

def getUserInfo(id):
    return Users.query.filter_by(id=id).first()

def activeUser(ids,fromno):
    exist = Users.query.filter_by(id=ids,mobile=fromno).first()
    if exist:
        exist.mobileActive=1
        db.session.commit()
        return True
    return False

def addUsersstockgroup(usg):
    exist = Usersstockgroup.query.filter_by(userid=usg.userid,name=usg.name).first()
    if not exist:
        db.session.add(usg)
        db.session.commit()
        return 1
    else:
        return 0

def getUsersstockgroup(userID):
    ug =  Usersstockgroup.query.filter_by(userid=userID).all()
    return rowsdict(ug)

def delUsersstockgroup(id,userid):
    usg = Usersstockgroup.query.filter_by(id=id,userid=userid).first()
    if usg:
        db.session.delete(usg)
        db.session.commit()
        return 1
    return 0
    

    #return ug
    #return ug.serialize()

def UserMobileIsAvtive(uid):
    return db.session.query(Users.mobileActive).filter_by(id=uid).scalar()
    
def load_user(id):
    return Users.query.get(int(id))

def getUserName(id):
    return db.session.query(Users.name).filter_by(id=id).scalar()
    