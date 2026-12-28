from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/',methods=['GET'])
def index():
    return render_template('index.html', \
            title = "Form Sample", \
            message ="お名前は"
            )
@app.route('/',methods=['POST'])
def form():
    ck = request.form.get('check')
    rd = request.form.get('radio')
    sel = request.form.get('sel')
    return render_template('index.html', \
                title= "Form sample",\
                message=[ck,rd,sel])