from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from os import getenv
from flask_login import LoginManager

"""
import os
import Bource
import Bource.Config as DB
from Bource.Download import (
    get_all_price,
    get_stock_detail,
    get_stock_groups,
    get_stock_ids,
    update_group,
    update_stock_price,
)
from Bource.Model import StockPrice, Stocks, get_asset

from .initializer import init_db, fill_db
"""
#if not os.path.isfile(db.db_path):
  #  print("No database founded.")
  #  init_db()
  #  fill_db()