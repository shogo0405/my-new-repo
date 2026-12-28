import random
from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    n = random.randrange(5,10)
    data = []
    for n in range(n):
        data.append(random.randrange(0,100))
    return render_template('index2.html',\
        title="Template Sample",\
        message='合計を計算する',\
        data=data
        )
@app.template_filter('sum')
def sum_filter(data):
    total = 0
    for item in data:
        total += item
    return total

app.jinja_env.filters['sum']=sum_filter

@app.route('/next', methods=['GET'])
def next():
    return render_template('next.html',\
        title="Next Page",\
        message='これは別ページのサンプル',\
        data=['one','two','three']
    )
@app.route('/',methods=['POST'])
def form():
    return render_template('index2.html', \
                title= "Index with Jinja",\
                message="テスト")

