from flask import Flask
from flask_appbuilder import AppBuilder
from flask_appbuilder.models.sqla.base import SQLA


db = SQLA()
app = Flask(__name__)
app.config.from_object("config")
db.init_app(app)
with app.app_context():
    appbuilder = AppBuilder(app, db.session)
    db.create_all()
