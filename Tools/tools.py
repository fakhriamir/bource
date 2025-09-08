import base64
import json
import re
import uuid
from base64 import b64decode
from datetime import datetime
from flask import session
#import pandas as pd
from cryptography.fernet import Fernet
from Model.users import Userslogin, AddLoginUser, getUserName
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.inspection import inspect
from sqlalchemy.types import CHAR, TypeDecorator

#from Model import *
from Tools.converter import *

key = b'f7-20Ai81VLDageniLPPfy35v8Psb3Y7lFUgrIsdINU='


def LoginUser(uid, ip):
    #myd = datetime.today()
    uslogin = Userslogin(userid=uid, edate=datetime.now(), ip=ip)
    AddLoginUser(uslogin)
    sval = "%i@%s@%s" % (uid,
                         str(datetime.now().strftime('%Y-%m-%d %H:%M:%S')), ip)
    session["loginUser"] = encrypt(sval)
    session["UserMenu"] = '<div id="UserMenu"><i class="fa fa-user fff"></i> %s </div>' % getUserName(
        uid)


def GetSession(name):
    if not session.get(name):
        return ""
    return session[name]


def getLoginUserID():
    if(not session.get("loginUser")):
        return -1
    if(session["loginUser"] == ""):
        return -1
    try:
        sv = decrypt(session["loginUser"])
        # print(sv)
        # sv=
        # print(sv)
        return int(sv.split('@')[0])
    except:
        return -1


def getISUserLogin():
    if(not session.get("loginUser")):
        return False
    if(session["loginUser"] == ""):
        return False
    try:
        sv = decrypt(session["loginUser"])

        return True
    except:
        return False


class Serializer(object):
    def serialize(self):
        return {c: getattr(self, c) for c in inspect(self).attrs.keys()}

    @staticmethod
    def serialize_list(l):
        return [m.serialize() for m in l]


def convertToDate(indate):
    return datetime.strptime(str(indate)+" 12:0:0", '%Y%m%d %H:%M:%S').date()


class GUID(TypeDecorator):

    """Platform-independent GUID type.
    Uses PostgreSQL's UUID type, otherwise uses
    CHAR(32), storing as stringified hex values.
    """
    impl = CHAR

    def load_dialect_impl(self, dialect):
        if dialect.name == 'postgresql':
            return dialect.type_descriptor(UUID())
        else:
            return dialect.type_descriptor(CHAR(32))

    def process_bind_param(self, value, dialect):
        if value is None:
            return value
        elif dialect.name == 'postgresql':
            return str(value)
        else:
            if not isinstance(value, uuid.UUID):
                return "%.32x" % uuid.UUID(value).int
            else:
                # hexstring
                return "%.32x" % value.int

    def process_result_value(self, value, dialect):
        if value is None:
            return value
        else:
            if not isinstance(value, uuid.UUID):
                value = uuid.UUID(value)
            return value


def getPercentageDiff(tp, np):
    ot = ((np-tp)/tp)*100
    ot = round(ot, 3)
    return ot


def convert_en_numbers(input_str):
    """
    Converts English numbers to Persian numbers
    :param input_str: String contains English numbers
    :return: New string with Persian numbers
    """
    mapping = {
        '0': '۰',
        '1': '۱',
        '2': '۲',
        '3': '۳',
        '4': '۴',
        '5': '۵',
        '6': '۶',
        '7': '۷',
        '8': '۸',
        '9': '۹',
        '.': '.',
    }
    return _multiple_replace(mapping, input_str)


def convert_en_characters(input_str):
    """
        Assumes that characters written with standard persian keyboard
        not windows arabic layout
    :param input_str: String contains English chars
    :return: New string with related characters on Persian standard keyboard
    """
    input_str = input_str.lower()
    mapping = {
        'q': 'ض',
        'w': 'ص',
        'e': 'ث',
        'r': 'ق',
        't': 'ف',
        'y': 'غ',
        'u': 'ع',
        'i': 'ه',
        'o': 'خ',
        'p': 'ح',
        '[': 'ج',
        ']': 'چ',
        'a': 'ش',
        's': 'س',
        'd': 'ی',
        'f': 'ب',
        'g': 'ل',
        'h': 'ا',
        'j': 'ت',
        'k': 'ن',
        'l': 'م',
        ';': 'ک',
        "'": 'گ',
        'z': 'ظ',
        'x': 'ط',
        'c': 'ز',
        'v': 'ر',
        'b': 'ذ',
        'n': 'د',
        'm': 'ئ',
        ',': 'و',
        '?': '؟',
        '`': 'پ',
        '\\': 'ژ',
    }
    return _multiple_replace(mapping, input_str)


def convert_ar_numbers(input_str):
    """
    Converts Arabic numbers to Persian numbers
    :param input_str: String contains Arabic numbers
    :return: New str and replaces arabic number with persian numbers
    """
    mapping = {
        '١': '۱',  # Arabic 1 is 0x661 and Persian one is 0x6f1
        '٢': '۲',  # More info https://goo.gl/SPiBtn
        '٣': '۳',
        '٤': '۴',
        '٥': '۵',
        '٦': '۶',
        '٧': '۷',
        '٨': '۸',
        '٩': '۹',
        '٠': '۰',
    }
    return _multiple_replace(mapping, input_str)


def convert_fa_numbers(input_str):
    """
    This function convert Persian numbers to English numbers.

    Keyword arguments:
    input_str -- It should be string
    Returns: English numbers
    """
    mapping = {
        '۰': '0',
        '۱': '1',
        '۲': '2',
        '۳': '3',
        '۴': '4',
        '۵': '5',
        '۶': '6',
        '۷': '7',
        '۸': '8',
        '۹': '9',
        '.': '.',
    }
    return _multiple_replace(mapping, input_str)


def convert_ar_characters(input_str):
    """
    Converts Arabic chars to related Persian unicode char
    :param input_str: String contains Arabic chars
    :return: New str with converted arabic chars
    """
    mapping = {
        'ك': 'ک',
        'دِ': 'د',
        'بِ': 'ب',
        'زِ': 'ز',
        'ذِ': 'ذ',
        'شِ': 'ش',
        'سِ': 'س',
        'ى': 'ی',
        'ي': 'ی'
    }
    return _multiple_replace(mapping, input_str)


def _multiple_replace(mapping, text):
    """
    Internal function for replace all mapping keys for a input string
    :param mapping: replacing mapping keys
    :param text: user input string
    :return: New string with converted mapping keys to values
    """
    pattern = "|".join(map(re.escape, mapping.keys()))
    return re.sub(pattern, lambda m: mapping[m.group()], str(text))


def encrypt(instr):
    #mykey = Fernet.generate_key()
    # print(mykey)
    #keyb = b64decode(key)
    f = Fernet(key)
    return f.encrypt(instr.encode())


def decrypt(instr):
    #keyb = b64decode(key)
    f = Fernet(key)
    return f.decrypt(instr).decode()


def GetUserToken(req):
    #print("%s!%s!%s!%s" %(getLoginUserID(),req.user_agent.browser,req.user_agent.version , datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
    enb = encrypt("%s!%s!%s!%s" % (getLoginUserID(), req.user_agent.browser,
                  req.user_agent.version, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
    return enb


def CheckUserToken(req, token):
    #token = req.headers["token"]
    # ua = req.user_agent#parser(req.headers['user-agent']);
    if token == None or token == "":
        return False

    tok = decrypt(token)
    if tok == "":
        return False
    array = tok.split('!')
    if len(array) != 4:
        return False
    if req.user_agent.browser != array[1]:
        return False
    if req.user_agent.version != array[2]:
        return False
    tt = date_full_date_to_int(str(array[3]))
    diff = ((datetime.now().timestamp() - tt) / 60)
    if diff > 20:
        return False
    return True


def GetToken(req):
    print("%s!%s!%s" % (req.user_agent.browser, req.user_agent.version,
          datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
    return encrypt("%s!%s!%s" % (req.user_agent.browser, req.user_agent.version, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))


def checkToken(req, token):
    #token = req.headers["token"]
    # ua = req.user_agent#parser(req.headers['user-agent']);
    if token == null or token == "":
        return False

    tok = decrypt(token)
    if tok == "":
        return False
    array = tok.split('!')
    if len(array) != 3:
        return False
    if req.user_agent.browser != array[0]:
        return False
    if req.user_agent.version != array[1]:
        return False
    tt = date_full_date_to_int(str(array[2]))
    diff = ((datetime.now().timestamp() - tt) / 60)
    if diff > 20:
        return False
    return True


def is_int(val):
    try:
        value = int(val)
        return True
    except:
        return False


def pandasToJson(pan, orient="records"):
    #pan['time'] = pd.to_datetime(pan['time'], format='%Y-%m-%d')
    result = pan.to_json(orient=orient)
    parsed = json.loads(result)
    return json.dumps(parsed).encode('utf8')


def checkspcharacter(string):
    regex = re.compile('"+-[@_!#$%^&*()<>?/\|}{~:]')
    if(regex.search(string) == None):
        return False
    else:
        return True
