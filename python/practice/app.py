from urllib.parse import parse_qs, urlparse
from http.server import BaseHTTPRequestHandler, HTTPServer
#load html
with open('index.html',mode='r')as f:
    index = f.read()

with open('next.html',mode='r')as f:
    next = f.read()

routes=[]
def route(path,method):
    routes.append((path,method))

#add route setting
route('/','index')
route('/index','index')
route('next','next')


class HelloServerHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        global routes
        _url = urlparse(self.path)
        for r in routes:
            if (r[0] == _url.path):
                eval('self.' + r[1] + '()')
                break
        else:
            self.error()

#index action
    def index(self):
        self.send_response(200)
        self.end_headers()
        html = index.format(
            title = 'Hello',
            message = 'ようそこ、HTTPServerの世界へ'
            )
        self.wfile.write(html.encode('utf-8'))
        return

#next action
    def next(self):
        _url = urlparse(self.path)
        query =parse_qs(_url.query)
        id = query['id'][0]
        password = query['pass'][0]
        msg = 'id=' + id + ', password=' + password
        self.send_response(200)
        self.end_headers()
        html = next.format(
            message = msg,
            data = query
        )
        self.wfile.write(html.encode('utf-8'))
        return

#error action
    def error(self):
        self.send_error(404,"CANNOT ACCESS")
        return

HTTPServer(('',8000),HelloServerHandler).serve_forever()