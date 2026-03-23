from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Oke saja"

if __name__ == '__main__':
    app.run(debug=True)