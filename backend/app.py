from flask import Flask, request

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('itemName')
    desc = request.form.get('itemDescription')
    return f"Received: {name} - {desc}"

app.run(host='0.0.0.0', port=5000)