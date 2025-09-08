import flask,requests,json
from dbConf import *
from flask import render_template,Flask, request, jsonify,redirect,url_for
#from Model import symbols,Users,Forms
from Model.symbols import Symbols
from Model.users import Users
from Tools.downdata import *
from datetime import datetime,timedelta
from routes.admin import adminroute
from routes.view import viewroute
from routes.update import updateroute
from routes.api import apiroute
from routes.chart import chartroute
from routes.my import myroute
from routes.apimy import apimyroute

#app = Flask(__name__)
# app.config.from_object('config')
# config file has STATIC_FOLDER='/core/static'
#   app.static_url_path=app.config.get('STATIC_FOLDER')

   # set the absolute path to the static folder
#app.static_folder=app.root_path + "www"

app.register_blueprint(apiroute)
app.register_blueprint(adminroute)
app.register_blueprint(viewroute)
app.register_blueprint(updateroute)
app.register_blueprint(chartroute)
app.register_blueprint(myroute)
app.register_blueprint(apimyroute)
#app.register_blueprint(apiroute)

@app.route("/")
@app.route("/main")
def main():
    #get_day_detail(46348559193224090,'20201202',99999999)
    #print(get_dayinfo(46348559193224090))
    #get_share_info(46348559193224090))#افزایش سرمایه ها
    #get_share_adjust_info(46348559193224090)) #سود
    #get_all_day_trade(55254206302462116)
    return render_template("view/index.html",token=GetToken(request),sh=getShakhesData(),charts=viewChart(), document_title="پیش بینی")

'''@app.errorhandler(Exception)
def server_error(err):
    addErrors(Errors(code=102,edate=datetime.now(),body=str(err)))
    return "exception", 500
'''
@app.errorhandler(404)
def page_not_found(e):
    # note that we set the 404 status explicitly
    return render_template('error/404.html'), 404

@app.errorhandler(403)
def page_not_found(e):
    return render_template('error/403.html'), 403

'''@app.errorhandler(201)
def page_request_OK(e):
    return render_template('error/200.html'), 201
'''


if __name__ == '__main__':
    #app.run(debug=True)
    app.run(host='127.0.0.1', port=5000,debug=True)
    #app.run(host='192.168.100.98', port=5000,debug=True)
