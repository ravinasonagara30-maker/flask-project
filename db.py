from flask import Flask,request
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/class'
app.config['SQLALCHEMY_MODIFICATIONS']= False
db= SQLAlchemy (app)

class mysql (db.Model):
    name=db.Column(db.String(80), primary_key=True)
    age=db.Column(db.String(80), nullable=False)
    city=db.Column(db.String(120),nullable=False)

@app.route('/')
def index():
    name="ruhi"
    age="11"
    city="jamnagar"
    entry = mysql(name=name, age=age, city=city)
    db.session.add(entry)
    db.session.commit()
    return "success"

app.run(debug=True)