import requests
import ast
import json
import pytz
import time
#import certifi
#import lxml.html
from dbConf import *
from Tools.converter import *
from Model.share import *
from Model.price import *
from Model.other import *

from lxml import etree
from datetime import datetime
import xml.etree.ElementTree as ET


class Serializer(object):

    def serialize(self):
        return {c: getattr(self, c) for c in inspect(self).attrs.keys()}

    @staticmethod
    def serialize_list(l):
        return [m.serialize() for m in l]


def get_var_from_Page(text, var_name):

    # fins start position
    start_pos = text.find(var_name)
    # print(start_pos)
    if start_pos < 0:
        result = False
        error = 'cant find start position'
        return result, error

    start_pos += len(var_name)
    # print(start_pos)
    # fins end position
    end_pos = text.find(';', start_pos)
    # print(end_pos)
    if end_pos < 0:
        result = False
        error = 'cant find end position'
        return result, error

    # if result is True:
    var_str = str(text[start_pos:end_pos])
    # print(var_str)
    """if len(var_str) > 15000000:
        result = False
        error = 'cant get list: much long list'
        return result, error"""

    try:
        # self.print_c('{3}  start_pos:{0}  end_pos:{1}  var_str_len:{2}'.format(start_pos, end_pos, len(var_str), var_name))
        var_list = ast.literal_eval(var_str)
        result = var_list
        error = None
    except Exception as e:
        result = False
        error = 'get_var_list error: {0}'.format(str(e))

    return result, error


def get_todayinfo(id, edate):
    id = int(id)
    info = []
    url7 = 'http://www.tsetmc.com/tsev2/data/instinfodata.aspx?i=%i&c=' % id
    data7 = requests.get(url7)
    content7 = data7.content.decode('utf-8').split(';')
    con1 = content7[0]
    infodata = []
    item = con1.split(',')
    try:
        price = None
        if len(item) == 13:
            # last_tarde_time=item[0],
            price = Price(bid=id, edate=edate, lastp=item[1], closep=item[2], firstp=item[3], yesterdayp=item[4],
                          maxtradedp=item[5], mintradedp=item[6], count=item[7], volume=item[8], value=item[9], c1=item[10], c2date=item[11], c3=item[12])
        if len(item) == 14:
            price = Price(bid=id, edate=edate, lastp=item[2], closep=item[3], firstp=item[4], yesterdayp=item[5],
                          maxtradedp=item[6], mintradedp=item[7], count=item[8], volume=item[9], value=item[10], c1=item[11], c2date=item[12], c3=item[13])
        if price != None:
            addPrice(price)
            print(price.bid)
    except Exception as e:
        addErrors(Errors(code=104, edate=datetime.now(), body=str(e)))
    try:
        if content7[2] !="":#safffff
            item = content7[2].split(',')
            for row in item:
                if row=="":
                    continue
                dt=row.split('@')
                sq = Symbolqueue(bid=id,edate=edate,bcnt=dt[0],bvol=dt[1],bfee=dt[2],sfee=dt[3],svol=dt[4],scnt=dt[5])
                addSymbolqueue(sq)
        if content7[4] !="":
            item = content7[4].split(',')
            # print(len(item))
            buyer = Buyer(bid=id, edate=edate, pbvo=item[0], lbvo=item[1], psvo=item[3], lsvo=item[4],
                        pbc=item[5], lbc=item[6], psc=item[8], lsc=item[9])
            addBuyer(buyer)
            print(buyer.bid)
    except Exception as e:
        addErrors(Errors(code=103, edate=datetime.now(), body=str(e)))

        #detail_record = {'index':index, 'time':time, 'volume': volume, 'price': price}
        # trade_detail.append(detail_record)
    """con1 = content7[2]
    try:
        info = [{**infodata[0], **infodata[1]}]
    except:
        info.append(infodata[0])
        pass
    ite = con1.split(',')
    for it in ite:
        try:
            i = it.split('@')
            info.append(dict(buy_count=i[0], buy_volume=i[1], buy_price=i[2],
                             sell_price=i[3], sell_volume=i[4], sell_count=i[5]))
        except:
            pass"""
    # return info

def get_tinyPrice(id,edate):
    link = 'http://www.tsetmc.com/tsev2/data/TradeDetail.aspx?i=%i' %id
    print(link)
    response = requests.get(link)
    json_file = response.text
    xml = ET.fromstring(str(json_file))
    
    for i in xml:
        pricetiny = Pricetiny(bid=id, ord=i[0].text, ptime=i[1].text, vol=i[2].text,
                price=int(float(i[3].text)), edate=edate)
        addPricetiny(pricetiny)

def get_pricemin(id,code,res):
    #https://rlcchartapi.tadbirrlc.com/ChartData/history?symbol=IRO1MKBT0001&resolution=30&from=1605217701&to=1611317601
    link='https://rlcchartapi.tadbirrlc.com/ChartData/history?symbol=%s&resolution=%i&from=1009975116&to=1611316896' %(code,res)
    #link = 'http://dev.tsetmc.com/tsev2/data/TradingViewInfo.aspx?functionType=history&symbol=%i&resolution=5&from=1010755200&to=1621265142' %id
    data2 = requests.get(link)
    content2 = data2.content.decode('utf-8')
    if content2=="":
        return
    try:
        #json_dictionary = json.loads(content2)
        #print("%i -- %i --%i--%i--%i" %(id,len(json_dictionary['t']),len(json_dictionary['o']),len(json_dictionary['c']),len(json_dictionary['h'])))
        #for i in range(0,len(json_dictionary['t'])):
        #pm= Pricemin(bid=id,highp=json_dictionary['h'][i],lowp=json_dictionary['l'][i],openp=json_dictionary['o'][i],closep=json_dictionary['c'][i],volume=json_dictionary['v'][i],dt=json_dictionary['t'][i])
        pm= Pricemin(bid=id,min=res,dt=content2)
        addPricemin(pm)
            #print(date_int_to_date(json_dictionary['t'][i]))
            #dt=datetime(1970, 1, 1) + timedelta(seconds=(json_dictionary['t'][i]/1000))
            #print(dt)

        print("%s--%i" %(code,res))
    except:
        print("error %i" %id)

def get_dayprice(id,edate):
    url2 = 'http://www.tsetmc.com/tsev2/chart/data/IntraDayPrice.aspx?i=%i' % id
    print(url2)
    data2 = requests.get(url2)
    content2 = data2.content.decode('utf-8').split(';')
    if content2[0]=="":
        return
    for item in content2:
        item = item.split(',')
        priceday = Priceday(bid=id,edate=edate,time=item[0], highp=item[1], lowp=item[2],
                                 openp=item[3], closep=item[4], volume=item[5])
        addPriceday(priceday)


def get_clienttype_history(id):
    url10 = 'http://www.tsetmc.com/tsev2/data/clienttype.aspx?i=%i' % id
    data10 = requests.get(url10)
    content10 = data10.content.decode('utf-8').split(";")
    clienttype = []
    for item in content10:
        item = item.split(',')
        try:
            dd.xx(dict(date=item[0], haghighi_buy_count=item[1], hoghughi_buy_count=item[2], haghighi_sell_count=item[3], hoghughi_sell_count=item[4], haghighi_buy_volume=item[5], hoghughi_buy_volume=item[6],
                       haghighi_sell_volume=item[7], hoghughi_sell_volume=item[8], haghighi_buy_value=item[9], hoghughi_buy_value=item[10], haghighi_sell_value=item[11], hoghughi_sell_value=item[12]))
        except:
            pass
    return clienttype


def get_history(id, num):
    url8 = 'https://members.tsetmc.com/tsev2/data/InstTradeHistory.aspx?i=%i&Top=%i&A=0' % (
        id, num)
    data8 = requests.get(url8)
    content8 = data8.content.decode('utf-8').split(';')
    history = []
    for item in content8:
        item = item.split('@')
        try:
            history.append(dict(date=item[0], max_price=item[1], min_price=item[2], close_price=item[3], last_price=item[4],
                                first_price=item[5], yesterday_price=item[6], value=item[7], volume=item[8], count=item[9]))
        except:
            pass
    return history


def get_share_info(id):
    # افزایش سرمایه
    error = None
    result = list()
    url = 'http://www.tsetmc.com/Loader.aspx?Partree=15131H&i=%i' % (id)
    response = requests.get(url)
    rtext = response.content.decode('utf-8')

    # check response code
    if response.status_code != 200:
        error = 'html error code:{0}'.format(response.status_code)
        result = False
        return result, error

    # -------------------
    start_pos = 0
    end_pos = 0
    offset = 0
    tr_list = list()
    td_list = list()
    while start_pos >= 0 and end_pos >= 0:
        start_pos = rtext.find('<tr>', offset)
        if start_pos < 0:
            continue
        start_pos += 4  # len(var_name)

        # fins end position
        end_pos = rtext.find('</tr>', start_pos)
        if end_pos < 0:
            continue

        try:
            row_str = str(rtext[start_pos:end_pos])
            tr_list.append(row_str)
        except Exception as e:
            error = str(e)
            result = False
            return result, error
        offset = end_pos

    if len(tr_list) < 1:
        error = 'error to get adjusted data'
        result = False
        return result, error

    elif len(tr_list) == 1:
        # error = None
        # result = True
        return result, error

    else:
        for row in tr_list:
            start_pos = 0
            end_pos = 0
            offset = 0
            td_list.clear()

            while start_pos >= 0 and end_pos >= 0:
                start_pos = row.find('<td>', offset)
                if start_pos < 0:
                    continue
                start_pos += 4  # len(var_name)

                # fins end position
                end_pos = row.find('</td>', start_pos)
                if end_pos < 0:
                    continue

                try:
                    row_str = str(row[start_pos:end_pos])
                    td_list.append(row_str)
                except Exception as e:
                    error = str(e)
                    result = False
                    return result, error
                offset = end_pos

            if len(td_list) > 0:
                try:
                    dt_list = td_list[0].split('/')
                    dt = int(dt_list[0]) * 10000 + \
                        int(dt_list[1]) * 100 + int(dt_list[2])
                    # --
                    start = td_list[1].find('<div class=\'ltr\' title="') + 24
                    end = td_list[1].find('">')
                    if start < 0 or end < 0:
                        new = int(td_list[1].replace(',', ''))
                    else:
                        new = int(td_list[1][start:end].replace(',', ''))
                    # --
                    start = td_list[2].find('<div class=\'ltr\' title="') + 24
                    end = td_list[2].find('">')

                    if start < 0 or end < 0:
                        old = int(td_list[2].replace(',', ''))
                    else:
                        old = int(td_list[2][start:end].replace(',', ''))

                    result.append([dt, new, old])

                except Exception as e:
                    error = str(e)
                    result = False
                    return result, error
        if len(result) > 0:
            for item in result:
                date_m = jalali_to_gregorian_int(item[0])
                share = Shares(bid=id, edate=convertToDate(date_m), type=1,
                               old=item[2], new=item[1])
                addShareCheck(share)
        return result, error


def get_share_adjust_info(id):
    # سود
    error = None
    result = list()
    url = 'http://www.tsetmc.com/Loader.aspx?Partree=15131G&i=%i' % (id)
    response = requests.get(url)
    rtext = response.content.decode('utf-8')

    # check response code
    if response.status_code != 200:
        error = 'html error code:{0}'.format(response.status_code)
        result = False
        return result, error

    # -------------------
    start_pos = 0
    end_pos = 0
    offset = 0
    tr_list = list()
    td_list = list()
    while start_pos >= 0 and end_pos >= 0:
        start_pos = response.content.decode('utf-8').find('<tr>', offset)
        if start_pos < 0:
            continue
        start_pos += 4  # len(var_name)

        # fins end position
        end_pos = rtext.find('</tr>', start_pos)
        if end_pos < 0:
            continue

        try:
            row_str = str(rtext[start_pos:end_pos])
            tr_list.append(row_str)
        except Exception as e:
            error = str(e)
            result = False
            return result, error
        offset = end_pos

    if len(tr_list) < 1:
        error = 'error to get adjusted data'
        result = False
        return result, error

    elif len(tr_list) == 1:
        # error = None
        # result = True
        return result, error

    else:
        for row in tr_list:
            start_pos = 0
            end_pos = 0
            offset = 0
            td_list.clear()

            while start_pos >= 0 and end_pos >= 0:
                start_pos = row.find('<td>', offset)
                if start_pos < 0:
                    continue
                start_pos += 4  # len(var_name)

                # fins end position
                end_pos = row.find('</td>', start_pos)
                if end_pos < 0:
                    continue

                try:
                    row_str = str(row[start_pos:end_pos])
                    td_list.append(row_str)
                except Exception as e:
                    error = str(e)
                    result = False
                    return result, error
                offset = end_pos

            if len(td_list) > 0:
                try:
                    dt_list = td_list[0].split('/')
                    dt = int(dt_list[0]) * 10000 + \
                        int(dt_list[1]) * 100 + int(dt_list[2])
                    result.append([dt,
                                   int(td_list[1].replace(',', '')),
                                   int(td_list[2].replace(',', ''))])

                except Exception as e:
                    error = str(e)
                    result = False
                    return result, error
        if len(result) > 0:
            for item in result:
                date_m = jalali_to_gregorian_int(item[0])
                share = Shares(bid=id, edate=convertToDate(date_m), type=2,
                               old=item[2], new=item[1])
                addShareCheck(share)

        return result, error

def daybuyerDown(bid):  # اطلاعات روز
    url8 = 'http://www.tsetmc.com/tsev2/data/instinfofast.aspx?i=%i&c=72' %(bid)
    data8 = requests.get(url8)
    content = data8.content.decode('utf-8').split(";")
    '''time.sleep(2)
    data8 = requests.get(url8)
    content9 = data8.content  # .decode('utf-8')
    time.sleep(3)
    data8 = requests.get(url8)
    content2 = data8.content  # .decode('utf-8')'''
    #0 12:date 13:time 5:PriceYesterday 3:payani 2:moamele 4:first 6:max 7:min 8:moamelatcnt 9:hajm moamelat 10:arzesh moamelat 
    #2 bcnt,bvol,bfee,sfee,svol,scnt
    #3 messages
    #5 vabaste
    if(len(content)!=9):
        return False
    pr = content[0].split(",")
    if len(pr) !=14:
        return
    price = Price(bid=bid, edate=convertToDate(pr[12]), lastp=pr[2], closep=pr[3], firstp=pr[4], yesterdayp=pr[5],
                          maxtradedp=pr[6], mintradedp=pr[7], count=pr[8], volume=pr[9], value=pr[10])
    addPrice(price)
    
    #4 bp, bl,,sp,sl,sumb,pbvol,lbvol,,psvol,lsvol
    by = content[4].split(",")
    if(content[4]==''):
        return
    #lbva=by[], lbavg=by[],
    buyer = Buyer(edate=convertToDate(date), bid=bid, lbc=by[0], lbvo=by[7],  pbc=by[66], pbvo=by[66],  pbva=by[66],
                              pbavg=by[66], lsc=by[66], lsvo=by[66], lsva=by[66], lsavg=by[66], psc=by[66],  psvo=by[66], psva=by[66], psavg=by[66])
    addBuyer(buyer)
    
    
    for item in by:
        item = item.split("@")


    

def get_all_day_trade(id):  # ریز معاملات در کل روز
    url8 = 'http://www.tsetmc.com/tsev2/data/TradeDetail.aspx?i=%i' % (id)
    data8 = requests.get(url8)
    content8 = data8.content  # .decode('utf-8')

    root = etree.fromstring(content8)

    for appt in root.getchildren():
        myrow = []
        for elem in appt.getchildren():
            if not elem.text:
                text = "None"
            else:
                text = elem.text
            myrow.append(text)
            #print(str(idx)+"-"+elem.tag + " => " + text)
        pricetiny = Pricetiny(bid=id, ord=myrow[0], ptime=myrow[1], vol=myrow[2],
                              price=myrow[3], edate=datetime.today().strftime('%Y-%m-%d'))
        addPricetiny(pricetiny)


def get_day_tinydetail(id, date):
    # try:
    print("%i - %s" % (id, date))
    if checkBuyer(id, date):
        url = 'https://cdn.tsetmc.com/Loader.aspx?ParTree=15131P&i=%i&d=%s' % (id, date)
        print("%s - %s" %(url,str(datetime.now())))
        data = requests.get(url, verify=False)
        content = data.content.decode('utf-8')
        print("downFinish %s" %str(datetime.now()))
        data, error = get_var_from_Page(content, "var ClientTypeData=")  # حقوقی حقیقی
        # print(data)
        if(data):
            if len(data) != 0:
                buyer = Buyer(edate=convertToDate(date), bid=id, lbc=data[1], lbvo=data[5], lbva=data[13], lbavg=data[17], pbc=data[0], pbvo=data[4],  pbva=data[12],
                              pbavg=data[16], lsc=data[3], lsvo=data[7], lsva=data[15], lsavg=data[19], psc=data[2],  psvo=data[6], psva=data[14], psavg=data[18])
                addBuyer(buyer)

        data, error = get_var_from_Page(
            content, "var IntraTradeData=")  # ریز معاملات روزانه
        # print(data)
        if(data):
            if len(data) != 0:
                #for item in data:
                tprice = Pricetiny(edate=convertToDate(date), bid=id, dt=data)
                addPricetiny(tprice)

        data, error = get_var_from_Page(
            content, "var InstrumentStateData=")  # وضعیت نماد
        # print(data)
        # print(data)
        if(data):
            if len(data) != 0:
                for item in data:
                    symbolestate = Symbolestate(
                        edate=convertToDate(date), bid=id, time=item[1], type=item[2])
                    addSymbolestate(symbolestate)
        print("UpFinish %s" %str(datetime.now()))
        
    # except Exception as e:
    #    addErrors(Errors(code=102,edate=datetime.now(),body=str(e)))


def get_day_detail(id, top=1):
    exist = False  # Price.query.filter_by(bid=id).first()
    if not exist:
        try:
            url8 = 'https://members.tsetmc.com/tsev2/data/InstTradeHistory.aspx?i=%s&Top=%s&A=0' % (
                id, top)
            print(url8)
            data8 = requests.get(url8, verify=False)
            content8 = data8.content.decode('utf-8').split(';')
            for item in content8:
                item = item.split('@')
                if(len(item)==10):
                    price = Price(bid=id, edate=item[0], maxp=float(item[1]), minp=float(item[2]), closep=float(item[3]), lastp=float(item[4]), firstp=float(item[5]), yesterdayp=float(item[6]), value=float(item[7]), volume=float(item[8]), count=float(item[9]))
                    addPrice(price)
        except Exception as e:
            addErrors(Errors(code=101, edate=datetime.now(), body=str(e)))

    """
    url = 'https://cdn.tsetmc.com/Loader.aspx?ParTree=15131P&i=%i&d=%s' % (id, date)
    #print(url)
    data = requests.get(url,verify=False)
    content = data.content.decode('utf-8')
    #print(content)
    data, error = get_var_from_Page(content, "var ClientTypeData=")  # حقوقی حقیقی
    #print(data)
    if(data):
        if len(data) != 0:
            buyer = Buyer(edate=date,bid=id,lbc=data[1],lbvo=data[5],lbva=data[13],lbavg=data[17], pbc=data[0], pbvo=data[4],  pbva=data[12],pbavg=data[16], lsc=data[3],lsvo=data[7], lsva=data[15], lsavg=data[19], psc=data[2],  psvo=data[6], psva=data[14], psavg=data[18])
            addBuyer(buyer)

    data, error = get_var_from_Page(content, "var IntraTradeData=")  # ریز معاملات روزانه
    #print(data)
    if(data):
        if len(data) != 0:
            for item in data:
                tprice = Pricetiny( edate=date,bid=id, ord = item[0], ptime = item[1], vol = item[2], price = item[3])
                addPricetiny(tprice)

    """


"""
def get_legal_person(id):
    url8='http://www.tsetmc.com/tsev2/data/TradeDetail.aspx?i=%i'% (id)
    data8=requests.get(url8)
    content8= data8.content#.decode('utf-8')
     person_legal_data, person_legal_data_error = self.get_var_list(response, var_name)
        if person_legal_data_error is not None:
            error = person_legal_data_error
            result = False
            return result, error
"""
"""from lxml import etree
tree = etree.parse('xmlfile')
for tag in tree.iter():
    if not len(tag):
        print (tag.tag, tag.text)"""


def get_messages(bid):
    url8 = 'http://www.tsetmc.com/Loader.aspx?Partree=15131W&i=%i' % (bid)
    data8 = requests.get(url8)
    text = data8.content.decode('utf-8')
    #q = etree.fromstring(content8)
    # q.findall('tr')
    # for node in q:
    #   print(node.text)
    while len(text) > 0:
        start_pos = text.find("<tr><th>")+8
        # print(start_pos)
        if start_pos < 0:
            text = ""
            break
        end_pos = text.find('</th>', start_pos)
        # print(end_pos)
        if end_pos < 0:
            text = ""
            break
        title = str(text[start_pos:end_pos])
        # print(title)
        start_pos = text.find("<th class='ltr'>")+16
        end_pos = text.find('</th>', start_pos)
        pdate = str(text[start_pos:end_pos])

        start_pos = text.find('<td colspan="2">')+17
        end_pos = text.find('<hr />', start_pos)
        body = str(text[start_pos:end_pos])
        pcdate = pdate.replace("/", "")
        #print(pcdate[:pcdate.find(' ')])
        endate = pcdate[:pcdate.find(' ')]
        endate = endate.replace("/", "")
        if(len(endate) == 4):
            endate = endate[:3]+"0" + endate[3:]
        if(len(endate) == 5):
            endate = endate[:2]+"0" + endate[2:]

        print(endate)

        edate = jalali_to_gregorian_int(int(endate))
        print(edate)
        mess = Messages(body=body, title=title, pdate=pdate,
                        edate=convertToDate(edate), bid=bid)
        addMessage(mess)
        # print(title+"***"+body+"***"+pdate)
        text = str(text[end_pos+5:])


async def getCodaldata():
    # https://search.codal.ir/api/search/v2/q?PageNumber=100

    # for i in range(12192,1):
    for i in range(1, 1550):
        url = 'https://search.codal.ir/api/search/v2/q?PageNumber=%i' % (i)
        print(url)
        data = requests.get(url, verify=False)
        content = data.content.decode('utf-8')
        check=0
        #print(content)
        jdata = json.loads(content)
        for item in jdata["Letters"]:
            codal = Codal(symbol=item["Symbol"],
                bid=getBidFromSym(item["Symbol"]),
                edate=convertToDate(jalali_to_gregorian_int(date_str_to_int(convert_fa_numbers(item["PublishDateTime"][:item["PublishDateTime"].find(" ")])))),
                tracingno=item["TracingNo"],
                companyname=item["CompanyName"],
                title=item["Title"],
                lettercode=item["LetterCode"],
                publishdatetime=item["PublishDateTime"],
                url=item["Url"],
                attachmenturl=item["AttachmentUrl"],
                pdfurl=item["PdfUrl"],
                excelurl=item["ExcelUrl"],
                xbrlurl=item["XbrlUrl"])
            add =addCodal(codal)
            if add==0:
                check=check+1
            if check>5:
                i=1500
                break
        time.sleep(10)


def Shakhes_get_data():
    
    #bourse_index = 32097828799138957
    #farabourse_index = 43685683301327984
    

    try:
        ind = Shakhes_Load()
        for item in ind:
            url8 = 'http://www.tsetmc.com/tsev2/chart/data/Index.aspx?i=%i&t=value' % (item.bid)
            print(url8)
            data8 = requests.get(url8, verify=False)
            content8 = data8.content.decode('utf-8').split(';')
            for row in content8:
                ri = row.split(',')
                edate= convertToDate(jalali_to_gregorian_int(date_str_to_int(ri[0])))
                sn = Shakhesnum(bid=item.bid,num=float(ri[1]),edate=edate)
                addShakhesnum(sn)

    except Exception as e:
        addErrors(Errors(code=120, edate=datetime.now(), body=str(e)))

    '''شاخص های موثر روز
    ind = Shakhes_Load()
    for item in ind:
        data, data_error =  get_shares_in_index(item.bid)
        for d in data:
            print(d)'''
   

def get_shares_in_index(index_id):
    error = None
    url = 'fhttp://www.tsetmc.com/Loader.aspx?ParTree=15131J&i=%i' %index_id
    data8 = requests.get(url)
    text = data8.content.decode('utf-8')
    # -------------------
    start_pos = 0
    end_pos = 0
    offset = 0
    id_list = list()
    while start_pos >= 0 and end_pos >= 0:

        start_pos = text.find('<tr id=\'', offset)
        if start_pos < 0:
            continue
        start_pos += 8  # len(var_name)

        # fins end position
        end_pos = text.find('\'>', start_pos)
        if end_pos < 0:
            continue

        try:
            var_str = str(text[start_pos:end_pos])
            var_id = int(var_str)
            id_list.append(var_id)
        finally:
            offset = end_pos

    return id_list, error
