from flask import Flask,session
from sqlalchemy import create_engine
from flask_sqlalchemy import SQLAlchemy
from flask.json import JSONEncoder

#from Tools.converter import *
#from flask.ext.session import Session
#from flask_session.__init__ import Session
#from flask_session_captcha import FlaskSessionCaptcha

#from flask_bcrypt import Bcrypt
#from flask_mongoalchemy import MongoAlchemy
#from flask_mongoengine import MongoEngine
from os import getenv
from flask_login import LoginManager
from flask import Blueprint
import datetime
from datetime import date

#from flask_cors import CORS
class CustomJSONEncoder(JSONEncoder):
    def default(self, obj):
        try:
            if isinstance(obj, date):
                return obj.isoformat()
            iterable = iter(obj)
        except TypeError:
            pass
        else:
            return list(iterable)
        return JSONEncoder.default(self, obj)

app = Flask(__name__)
app.json_encoder = CustomJSONEncoder

#serverIP = "192.168.100.99"
serverIP = "127.0.0.1"
#CORS(app)
#view = Blueprint('view', __name__, template_folder='view')
#app = Flask(__name__, template_folder='view')

#bcrypt = Bcrypt(app)
#mysql+pymysql://root:ali110ali@localhost/bource?charset=utf8
#mongodb///?Server=MyServer&Port=27017&Database=test&User=test&Password=Password
#postgresql+psycopg2://postgres:postgres@127.0.0.1/bource
#mongobi+mysqldb://user?source=auth_db:password@localhost:27017/bource
#mongobi://amir?source=auth_db:amir@localhost:27017/bource
app.config['SQLALCHEMY_DATABASE_URI'] = ('postgresql+psycopg2://postgres:postgres@%s/Bource13' %serverIP)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']= False
app.config['MONGOALCHEMY_DATABASE'] = 'bource'
app.config['SESSION_PERMANENT'] = False
#app.config['SESSION_COOKIE_NAME	'] = 'nbxsess'
#app.config['SECRET_KEY'] = 'nbxsecratkey!@#$%^&*()0987654321'
#app.config['secret_key'] = 'nbxsecratkey!@#$%^&*()0987654321'
#app.secret_key = 'nbxsecratkey!@#$%^&*()0987654321'
app.permanent_session_lifetime = datetime.timedelta(days=1)
app.session_cookie_name="language"
app.secret_key='nbxsecratkey!@#$%^&*()0987654321'
#app.config['SESSION_TYPE'] = 'sqlalchemy'
#app.config['SESSION_SQLALCHEMY_TABLE'] = 'sessiontbl'

db = SQLAlchemy(app)
#session = Session(app)

#session.app.session_interface.db.create_all()
pdb = create_engine('postgresql+psycopg2://postgres:postgres@%s/Bource13' %serverIP)

#Session(app)
#SESSION_TYPE ='sqlalchemy'
#SESSION_SQLALCHEMY
#SESSION_SQLALCHEMY_TABLE="sessiontbl"
#Session(app)

#login_manager = LoginManager(app)
#login_manager.login_view = 'login'


"""
from sqlalchemy import Column, Float, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base, declared_attr
from sqlalchemy.orm import sessionmaker
from sqlalchemy import *
from pathlib import Pathxx
import os
#import sqlite3
#home = str(Path.home())
#db_path = os.path.join(home + "/tse/" + "stocks.db")
#engine_path = "sqlite:///" + db_path
#creator = lambda: sqlite3.connect('file::memory:?cache=shared', uri=True) # Add caching into sqlalchemy
#engine = create_engine(engine_path,creator=creator)
engine = create_engine("mysql+pymysql://root:ali110ali@localhost/bource?charset=utf8")
#engine = create_engine("mysql+pymsql://user:pass@some_mariadb/dbname?charset=utf8_persian_ci")

#engine = create_engine(engine_path)


Session = sessionmaker()
Session.configure(bind=engine)
session = Session()


class ClassProperty(object):
    def __init__(self, fget):
        self.fget = fget

    def __get__(self, owner_self, owner_cls):
        return self.fget(owner_cls)

    def __repr__(self):
        return None


class QueryMixin:
    @ClassProperty
    def query(cls):
        return session.query(cls)

    def display(self):
        data = self.__dict__
        try:
            del data["_sa_instance_state"]
        except:
            pass
        return data


Base = declarative_base(cls=QueryMixin)
"""