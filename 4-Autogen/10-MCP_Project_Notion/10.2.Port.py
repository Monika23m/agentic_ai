from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/api/hello2', methods =['GET'])

def hello():
    return jsonify({'message':'Hello from windows via terminal'})


if __name__=='__main__':
    port = 7001
    os.environ['FLASK_ENV'] = 'development'
    
    app.run(port=port)
    