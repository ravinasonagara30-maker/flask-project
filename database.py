from flask import Flask, render_template, request
from flask_mysqldb import MySQL
app =Flask(__name__)

app.config[ 'MYSQL_HOST' ]='Localhost' 
app.config['MYSQL_USER']='root'
app.config[ 'MYSQL_PASSWORD']=''
app.config[ 'MYSQL_DB']="class"
mysql= MySQL(app)

@app.route('/')
def index():
    name="navya"
    age="10"
    city="jamnagar"

    name="pihu"
    age="19"
    city="rajkot"

    cur= mysql.connection.cursor()
    cur.execute("INSERT INTO mysql(name,age,city) VALUES(%s , %s, %s)", (name, age ,city))
    mysql.connection.commit()
    cur.close()
    return "success"

app.run(debug=True)
