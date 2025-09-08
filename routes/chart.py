import io
from io import BytesIO
from PIL import Image
from base64 import b64encode
from flask import Blueprint,make_response,request,send_file,Response
from urllib.parse import unquote
from xml.sax.saxutils import escape, unescape
import json
from Model.pndata import *
from Model.users import getuserPhoto
from Model.symbols import *
from Model.price import *
from Model.share import *
from Tools.tools import *
from datetime import datetime
chartroute = Blueprint('chartroute', __name__)

@chartroute.route("/cd/config")
def config():
#{"exchanges":[{"value":"","name":"همه","desc":null},{"value":"2","name":"OTC","desc":"فرابورس"},{"value":"9","name":"LME","desc":"بورس فلزات لندن"},{"value":"8","name":"","desc":"غیره"},{"value":"7","name":"IME","desc":"بورس کالا"},{"value":"6","name":"Energy","desc":"بورس انرژی"},{"value":"1","name":"TSE","desc":"بورس تهران"}],"symbols_types":[{"name":"همه","value":""},{"name":"شاخص","value":"exchange.index"},{"name":"آتی","value":"exchange.assettype:3"},{"name":"صندوق","value":"exchange.assettype:2"},{"name":"سپرده‌های بانکی","value":"exchange.assettype:19"},{"name":"مسکوکات","value":"exchange.assettype:21"},{"name":"کالا","value":"exchange.assettype:9"},{"name":"ارز","value":"exchange.assettype:8"},{"name":"اختیار معامله","value":"exchange.assettype:16"},{"name":"سلف","value":"exchange.assettype:12"},{"name":"گواهی سپرده کالایی","value":"exchange.assettype:17"},{"name":"سلف موازی","value":"exchange.assettype:13"},{"name":"اختیار تبعی فروش","value":"exchange.assettype:10"},{"name":"امتیاز تسهیلات مسکن","value":"exchange.assettype:5"},{"name":"اوراق","value":"exchange.assettype:4"},{"name":"املاک ومستقلات","value":"exchange.assettype:20"},{"name":"حق تقدم","value":"exchange.assettype:7"},{"name":"سایر دارایی ها","value":"exchange.assettype:6"},{"name":"سهام","value":"exchange.assettype:1"}],"supported_resolutions":["1","5","10","15","30","45","60","120","240","D","W","M","3M","6M","12M"],"supports_marks":true}
    return '{"supports_search":true,"supports_marks":true,"supports_timescale_marks":false,"supports_time":true,"supports_group_request":false,"exchanges":[{"value":"","desc":"همه","name":"همه"}],"symbols_types":[{"name":"همه","value":""},{"name":"سهم","value":"Exchange"},{"name":"صندوق","value":"Fund"},{"name":"اوراق","value":"Bond"},{"name":"شاخص","value":"Index"}],"supported_resolutions":["5","15","30","60","120","D","W","M"]}'
#return '{"supports_search":true,"supports_marks":true,"supports_timescale_marks":false,"supports_time":true,"supports_group_request":false,"exchanges":[{"value":"","desc":"همه","name":"همه"}],"symbols_types":[{"value":"","name":"همه"},{"value":"Exchange","name":"سهم"},{"value":"Fund","name":"صندوق"},{"value":"Bond","name":"اوراق"},{"value":"Index","name":"شاخص"}],"supported_resolutions":["1","5","10","15","30","60","180","D","W","M"]}'

@chartroute.route("/cd/symbol_info")
def symbolData():
    pdate = pd_get_all_symbol()
    return pandasToJson(pdate)

@chartroute.route("/cd/symbols")
def symbols(): 
    if not request.args.get("symbol"):
        return{}

    pdate = cd_getsymdata(request.args.get("symbol"))
    return pdate

@chartroute.route("/cd/search")
def searchsym():#<Request 'http://127.0.0.1:5000/cd/search?limit=30&query=A&type=&exchange=' [GET]>
    limit=int(request.args.get("limit"))
    query=convert_en_characters(request.args.get("query"))
    pdate = pd_get_Search_symbol(limit,query)
    return pandasToJson(pdate)

@chartroute.route("/cd/time")   
def time():
    dt = datetime.now()
    return str(int(dt.timestamp()))

@chartroute.route("/cd/marks")   
def marks():#marks?symbol=IRO1PNBA0001&from=1578718800&to=2114368200&resolution=D
    rfrom=int(request.args.get("from"))
    rto=int(request.args.get("to"))
    symbol=request.args.get("symbol")
    resolution=request.args.get("resolution")
    return cd_get_Share_marks(symbol,rfrom,rto,resolution)

#history?symbol=IRO1PNBA0001_3&resolution=D&from=1608725902&to=1609589902
@chartroute.route("/cd/history")   
def history():#http://127.0.0.1:5000/cd/history?symbol=undefined&resolution=D&from=1578484211&to=1609588271
    rfrom=int(request.args.get("from"))
    rto=int(request.args.get("to"))
    symbol=request.args.get("symbol")
    resolution=request.args.get("resolution")
    item = symbol.split('_')
    if is_int(resolution):
        return cd_get_price_min(item[0],rfrom,rto,resolution) 
    if resolution=="D":
        return cd_get_price(item[0],rfrom,rto) 
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')


#https://rahavard365.com/api/chart/settings/default?accountId=791229&entityType=exchange.asset&entityId=246&_=1609672634060
#http://127.0.0.1:5000/chart/2/sdsdfdsfsdf/cl/static/tv-chart.547dca23808868d07ef7.html
#http://127.0.0.1:5000/cd/settings/1.1/study_templates?client=b%26%2339%3BgAAAAABf8jGYDR8zFfx70yZCORm5MsC_pZJLABbtafbFYwHmqulPD25FyaMKRYpXPebu5GPm9F_uPpdkImTdlHf5Ym2bYEmSdNUd6-czSBbUjpUBOm1wX284KmYwxTKQSaK6iRDRVcmD%26%2339%3B&user=1111111%7D
#http://127.0.0.1:5000/cd/settings/1.1/charts?client=b%26%2339%3BgAAAAABf8jcJFM8iLUTXqEZYSvSofwU8TNQALujc3KuAaIK6Wprhq6lmFuo5ZlwxLP72_ZxSOlEH0Vj6bWULhdEx-cI_EOSkL_Fjlu9OeAM3OMFWHp2q47Ef3FFPvt9SCBEfyqXttiHt%26%2339%3B&user=1111111%7D
@chartroute.route("/cd/settings/1.1/charts" , methods=['GET'])   
def set_settings():
    if not CheckUserToken(request,request.args.get("client").encode()):
        return {"error"}
    uid = getLoginUserID()
    return getUsersChart(uid)

@chartroute.route("/cd/settings/1.1/charts" , methods=['POST'])   
def settings():
    if not CheckUserToken(request,request.args.get("client").encode()):
        return {"error"}
    uid = getLoginUserID()
    if(uid<=0):
        return {"error"}
    if(request.form.get("name") is None):
        return{"error"}
    uc = Userschart(userid=uid,name=request.form.get("name"),content=request.form.get("content"),symbol=request.form.get("symbol"),resolution=request.form.get("resolution")) 
    addUserschart(uc)

#cd/settings/1.1/charts?client=gAAAAABf9vjj-GijYTzvhBMY7_zJoBMTjWx_og8op4NMh6GeSpogxIul3hWHNFjK01ETbnj_M7fT3mUBKsezJJxIY3065k0v_vAhmviiFthCNE-69dDYq0_iCskj1derrACkVEFITJxq&user=1111111%7D HTTP/1.1
#http://127.0.0.1:5000/cd/settings/1.1/charts?client=gAAAAABf8koi0_4I0n1QYUDDf5QxQlCwDkHuuiOX6efP_QlPbdVi4t7amyRhDoUesIPB93CgsS4FIjiFetNzdqFBd4cyHFndoWciFEfE6rTaVr481D0NInOHLxCJp2Q5lXwltfg1vioV&user=1111111%7D

@chartroute.route("/cd/photosave/" , methods=['POST'])
#{"data":{"resultUrl":"/analysis/32021961","Id":"32021961"},"error":null,"meta":null}
def photosave():
    reqform = request.form.get("images")
    if reqform is None:
        return 'باید در سایت عضو باشید'
    uid = getLoginUserID()
    if uid<=0:
        return 'باید در سایت عضو باشید'
    y = json.loads(reqform)
    #try:
    uf = Usersphoto(userid=uid,image=y["charts"][0]["panes"][0]["content"])
    id = addUsersphoto(uf)
    return 'userPhoto/%i.png' %(id)
    #except:
    #    return '{"data":null,"error":"باید در سایت عضو باشید","meta":null}'

@chartroute.route('/userPhoto/<int:id>.png')
def get_image(id):
    image_binary = getuserPhoto(id)
    starter = image_binary.find(',')
    image_data = image_binary[starter+1:]
    decoded = base64.b64decode(image_data)
    response = make_response(decoded)
    response.headers.set('Content-Type', 'image/png')
    response.headers.set('Content-Disposition', 'attachment', filename='%s.png' % id)
    return response