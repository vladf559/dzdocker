from flask import Flask

app = Flask(__name__)

@app.route('/')

def funcia007():
    return"uraaa"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=6767)


