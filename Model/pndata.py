import pandas as pd 
from dbConf import pdb
import json
def pd_getPrice(bid):
    return pd.read_sql_query("SELECT edate as time,firstp as open,maxp as high, minp as low, lastp as close, volume FROM public.price where bid=%i order by edate" %bid,con=pdb)

def pd_getShaghesNum(bid):
    return pd.read_sql_query("SELECT edate as time,num as value FROM shakhesnum where bid=%i order by edate desc limit 100" %bid,con=pdb)

def pd_get_symbol(name):
    
    return pd.read_sql_query("SELECT  symbol,name as full_name, '' as description, code as ticker,'' as exchange, 'Exchange' as type FROM symbols",con=pdb)

def pd_create_pricetiny_partition(bid):
    #cur = pdb.cursor()

    comm  ="CREATE TABLE IF NOT EXISTS public.pricetiny_%i PARTITION OF public.pricetiny FOR VALUES FROM (%i) TO (%i)" %(bid,bid,(bid+1))
    pdb.execute(comm)
    comm  ="CREATE INDEX IF NOT EXISTS pricetiny_%i_index01 ON public.pricetiny_%i  (bid, edate, ord);" %(bid,bid)
    pdb.execute(comm)
        #return pd.execute(comm,con=pdb)


def pd_get_Search_symbol(limit,query):
    search = "%{}%".format(query)
    #data = 
    qu = "SELECT symbol,name as full_name, '' as description, symbol as ticker,'' as exchange, 'crypto' as type FROM symbols where symbol like %(sq)s limit 30"
    return pd.read_sql_query(qu,con=pdb,params={"sq":search})

def pncreatetable(bid,edate):
    #pdb.execute("truncate table pricetinycheck")
    dt = pd.read_sql("SELECT dt from pricetiny where bid=%i and edate='%s'" %(bid,edate),con=pdb)
    if dt.empty:
        return False
    val=str(dt.values[0][0]).replace("'","\"")
    y = json.loads(val)
    for item in y:
        pdb.execute("insert into Pricetinycheck(ord,ptime,vol,price) values(%s,'%s',%s,%s)" %(item[0],item[1],item[2],item[3]))
        
    return True

def pdgetClosePrice(bid,limit):
    return pd.read_sql_query("SELECT  edate,closep as close,maxp as high,minp as low,volume FROM price where bid=%i order by edate limit %i" %(bid,limit),con=pdb)

def pdgetSwingPrice(bid): #'Date_Time', 'Open', 'High', 'Low', 'Close'
    return pd.read_sql_query("SELECT  edate as date_time,closep as close,maxp as high,minp as low,firstp as open FROM price where bid=%i order by edate " %(bid),con=pdb)
def pdgetSwingPriceHLC(bid,endDate=None): #'Date_Time', 'Open', 'High', 'Low', 'Close'
    if endDate==None:
        return pd.read_sql_query("SELECT  edate as Date,closep as Close,maxp as High,minp as Low,firstp as Open,volume as Volume FROM price where bid=%i order by edate " %(bid),con=pdb)
    else:
        return pd.read_sql_query("SELECT  edate as Date,closep as Close,maxp as High,minp as Low,firstp as Open,volume as Volume FROM price where bid=%i  and edate<'%s' order by edate " %(bid,endDate),con=pdb)

def getsuggestion(id=0):
    if id==0:
        pdata = pd.read_sql_query("SELECT suggestion.id,type,edate,title,text,name, (SELECT count(*) FROM public.suggestionvote where sid=suggestion.id) as cnt ,(SELECT    sum(vote) FROM public.suggestionvote where sid=suggestion.id) as sum FROM public.suggestion inner join users on suggestion.usersid=users.id order by id desc",con=pdb)   
    else:
        pdata = pd.read_sql_query("select * from (SELECT   suggestion.id,type,edate,title,text,name, (SELECT   count(*) FROM public.suggestionvote where sid=suggestion.id) as cnt ,(SELECT    sum(vote) FROM public.suggestionvote where sid=suggestion.id) as sum FROM public.suggestion inner join users on suggestion.usersid=users.id) as t1  where t1.sum is not null order by sum desc",con=pdb)   
    return pdata.to_json(orient="table",date_format="iso")
    
