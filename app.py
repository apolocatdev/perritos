from flask import Flask, render_template, redirect, url_for
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/perritos')
def perritos():
    response = requests.get('https://dog.ceo/api/breeds/image/random/3')
    data = response.json()
    return render_template('perritos.html', images=data['message'])

if __name__ == '__main__':
    app.run(debug=True)



