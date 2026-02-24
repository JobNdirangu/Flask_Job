from flask import *
# create/ initialize flask app
app=Flask(__name__)

# define route/endpoints
@app.route("/api/home")
def home():
    return jsonify({"message":"Welcome to HOME API!"})

@app.route("/api/products")
def products():
    return jsonify({"message":"Welcome to products API"})

@app.route("/api/calc")
def calc():
    number1=10
    number2=20
    sum=number1+number2
    return jsonify({"Answer": sum})

if __name__=='__main__':
    app.run(debug=True)