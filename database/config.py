from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

SQLALCHEMY_DATABASE_URI = f'sqlite:///{os.path.join(os.getcwd(), "test.db")}'
SQLALCHEMY_TRACK_MODIFICATIONS = False