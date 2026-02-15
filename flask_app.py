from flask import Flask, request, jsonify, render_template
import pandas as pd

app = Flask(__name__, template_folder='frontend')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload_csv', methods=['POST'])
def upload_csv():
    file = request.files['file']
    df = pd.read_csv(file)
    # تحليل البيانات هنا...
    return jsonify({"message": "Data processed successfully!"})

if __name__ == "__main__":
    app.run(debug=True)