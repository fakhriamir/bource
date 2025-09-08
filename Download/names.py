import requests
import re
import time
import Config as db
#from Model import Stocks

# 

def market_list():
    url='http://www.tsetmc.com/tsev2/data/MarketWatchPlus.aspx'
    data=requests.get(url)
    content = data.content.decode('utf-8')
    parts = content.split('@')
    inst_price = parts[2].split(';')
    market=[]
    for item in inst_price:
        item=item.split(',')
        market.append(dict(id=item[0],code=item[1],symbol=item[2],name=item[3],first_price=item[5],close_price=item[6],last_price=item[7],count=item[8],volume=item[9],value=item[10],min_traded_price=item[11],max_treaded_price=item[12],yesterday_price=item[13],eps=item[14],base_volume=item[15],c2=item[16],table_id=item[17],group_id=item[18],max_allowed_price=item[19],min_allowed_price=item[20],type_of_symbol=item[22],all_count_of_symbol=item[21]))
    return market


def read_symbols(self):
    page_body = self.__get_data_from_server("http://www.tsetmc.com/tsev2/data/MarketWatchInit.aspx?h=0&r=0")
    page_components = page_body.split("@")
    first_part, second_part, symbols_data, other_symbols_data, *other = page_components
    symbols_splitted = symbols_data.split(";")
    bestLimit = self.__read_best_limits(other_symbols_data)
    for symbol_raw_data in symbols_splitted:
        symbol = self.__parse_symbol_data(symbol_raw_data)
        if(symbol.inscode in bestLimit):
            self.__merge_symbol_data(symbol, bestLimit[symbol.inscode])
        self.__symbols_data[symbol.iid] = symbol
        self.__symbols_data_by_id[symbol.inscode] = symbol


def get_stock_ids():
    url = "http://tsetmc.com/tsev2/data/MarketWatchPlus.aspx"
    r = requests.get(url)
    ids = set(re.findall(r"\d{15,20}", r.text))
    return list(ids)


def get_stock_groups():
    """
    group numbers from tccim, to avoid searching useless group numbers.
    its a helper for other parts of package to collect stock lists.
    """
    r = requests.get("http://www.tsetmc.com/Loader.aspx?ParTree=111C1213")
    groups = re.findall(r"\d{2}", r.text)
    return groups


def get_stock_detail(stock_id: str) -> "stock":
    """
    Dowload stocks detail and save them to the database.
    better not use it alone.
    Its not useful after first setup. ;)
    params
    ----------------
    stockk_id :
        an str of an interger or an integer if not started by 0 whicj represent  the Id 
        in tsetmc website i.e. arg i={stock_id} inside  the url
    group_id:
        int: number that represent group of stock
    """

    url = "http://www.tsetmc.com/Loader.aspx?ParTree=151311&i={}".format(
        stock_id)
    r = requests.get(url)
    stock = {"code": stock_id}
    stock["instId"] = re.findall(r"InstrumentID='([\w\d]*)|$',", r.text)[0]
    stock["insCode"] = (
        stock_id if re.findall(r"InsCode='(\d*)',",
                               r.text)[0] == stock_id else 0
    )
    stock["baseVol"] = float(re.findall(r"BaseVol=([\.\d]*),", r.text)[0])
    try:
        stock["name"] = re.findall(r"LVal18AFC='([\D]*)',", r.text)[0]
    except:
        return
    try:
        stock["group_name"] = re.findall(r"LSecVal='([\D]*)',", r.text)[0]
    except:
        return
    try:
        stock["title"] = re.findall(r"Title='([\D]*)',", r.text)[0]
    except:
        return
    try:
        stock["sectorPe"] = float(re.findall(
            r"SectorPE='([\.\d]*)',", r.text)[0])
    except:
        stock["sectorPe"] = None
    try:
        stock["shareCount"] = float(
            re.findall(r"ZTitad=([\.\d]*),", r.text)[0])
    except:
        stock["shareCount"] = None

    try:
        stock["estimatedEps"] = float(
            re.findall(r"EstimatedEPS='([\.\d]*)',", r.text)[0]
        )
    except:
        stock["estimatedEps"] = None
    stock["group_code"] = re.findall(r"CSecVal='([\w\d]*)|$',", r.text)[0]
    if stock["name"] == "',DEven='',LSecVal='',CgrValCot='',Flow='',InstrumentID='":
        return False

    exist = Stocks.query.filter_by(code=stock_id).first()
    if exist:
        exist.shareCount = stock["shareCount"]
        exist.baseVol = stock["baseVol"]
        exist.sectorPe = stock["sectorPe"]
        exist.estimatedEps = stock["estimatedEps"]
    else:
        db.session.add(Stocks(**stock))

    try:
        db.session.commit()
    except:
        print(f"stock with code {stock_id} exist")
        db.session.rollback()
    return stock


def fill_stock_table():
    """
    Download Stock Table,
    1- gets groups
    2- gets stock in groups
    3- download stock detail
    4- save them to database
    5- guides you to use the package
    """
    print("Downloading group ids...")
    stocks = get_stock_ids()
    for i, stock in enumerate(stocks):
        get_stock_detail(stock)
        print(
            f"downloading stocks details, changes: {(i+1)/len(stocks)*100:.1f}% completed",
            end="\r",
        )

    print("Add all groups, you can download stock price by following codes")
    print("from tehran_stocks import downloader")
    print(" downloader.download_all() # for downloading all data")
    print("downloader.download_group(group_id) # to download specefic group data")
    print("downloader.download_stock(stock) to downloand stock specefic")
