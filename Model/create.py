import Config as db
#from .Stocks import StockPrice
from .Users import Users
from .Symbols import Symbols
from .Symbole import Symbole
def create():
    #StockPrice.__table__.create(db.engine)
    #Stocks.__table__.create(db.engine)
    #Users.__table__.create(db.engine)
    #Symbols.__table__.create(db.engine)
    Symbole.__table__.create(db.engine)