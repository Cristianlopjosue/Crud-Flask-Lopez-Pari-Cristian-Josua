import os 

class Config:
    SECRET_KEY = "Hola auxi"

    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:@localhost/Gestion_de_cursos'
    SQLALCHEMY_TRACK_MODIFICATIONS = False