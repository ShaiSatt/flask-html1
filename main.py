from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/menu')
def menu():
    return render_template('menu.html')

@app.route('/submit_order', methods=['POST'])
def submit_order():
    return render_template('order_success.html')

if __name__ == '__main__':
    app.run(debug=True)