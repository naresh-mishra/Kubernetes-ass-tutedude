from flask import Flask, render_template,jsonify
from connections import coll
app = Flask(__name__)

@app.route('/')

def home():
    return jsonify({"message": "Welcome to Naresh App!"})

@app.route('/api/get')

def api():
    names=coll.find()
    result=[]
    for name in names:
        result.append(name['value'])
    result={
            'data':result
        }
    return jsonify(result)

@app.route('/api/add/<name>')

def add(name):
    coll.insert_one({'value':name})
    return jsonify({"message": f"{name} added successfully!"})

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=8000)