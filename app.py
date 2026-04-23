from flask import Flask, request, jsonify, render_template
from model import recommend_mobile, analyze_sentiment

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json
    price = int(data['price'])
    os_pref = data['os']
    priority = data['priority']
    results = recommend_mobile(price, os_pref, priority)
    return jsonify(results)

@app.route('/feedback', methods=['POST'])
def feedback():
    review = request.json['review']
    sentiment = analyze_sentiment(review)
    return jsonify({"sentiment": sentiment})

if __name__ == '__main__':
    app.run(debug=True)