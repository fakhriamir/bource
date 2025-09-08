from flask import Blueprint

adminroute = Blueprint('adminroute', __name__)

@adminroute.route("/admin/login")
def accountList():
    return "list of accounts"

@adminroute.route("/admin/")
def mainAdmin():
    return render_template("admin/index.html", document_title="مدیریت")

