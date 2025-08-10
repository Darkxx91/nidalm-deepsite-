from flask import Flask, send_from_directory
from flask_sockets import Sockets
import json
from agent import Agent

app = Flask(__name__, static_folder='../static')
sockets = Sockets(app)
agent = Agent()

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@sockets.route('/websocket')
def socket(ws):
    while not ws.closed:
        message = ws.receive()
        if message:
            response = agent.process_message(message)
            ws.send(json.dumps({'response': response}))

if __name__ == '__main__':
    from gevent import pywsgi
    from geventwebsocket.handler import WebSocketHandler
    server = pywsgi.WSGIServer(('0.0.0.0', 5000), app, handler_class=WebSocketHandler)
    server.serve_forever()
