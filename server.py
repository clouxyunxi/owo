from flask import Flask, request, send_file

app = Flask(__name__)

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/owo.html')
def owo_page():
    return send_file('owo.html')

@app.route('/owo.txt', methods=['GET', 'POST'])
def owo_file():
    if request.method == 'POST':
        content = request.data.decode('utf-8')
        with open('owo.txt', 'w', encoding='utf-8') as f:
            f.write(content)
        return 'OK'
    else:
        return send_file('owo.txt')

@app.route('/owo1.txt')
def owo1_file():
    return send_file('owo1.txt')

@app.route('/c.ico')
def favicon():
    return send_file('c.ico')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
