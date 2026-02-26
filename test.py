from flask import *


# initialize the flask app
app=Flask(__name__)

# create route
@app.route("/api/home")
def home():
    return jsonify({"Message":"Welcome to home Api"})

# create the product route
@app.route("/api/product")
def product():
    return jsonify({"message":"Welcome to product Api"})


# oute for adding two numbers
@app.route("/api/calc",methods=["POST"])
def calc():
    # request the data
    num1=request.form["num1"]
    num2=request.form["num2"]

    sum=int(num1)+int(num2)

    return jsonify({"Answer":sum})










@app.route('/api/floordivision',methods=['POST'])
def floordivision():
    num1=request.form['num1']
    num2=request.form['num2']
    floordivision=int(num1)//int(num2)
    return jsonify({'answer':floordivision})
app.run(debug=True)

























app.run(debug=True)