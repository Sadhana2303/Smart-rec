from flask import Flask, render_template, request
import json
import random

app = Flask(__name__)

with open('products.json') as f:
    products = json.load(f)


def get_cross_sell(category):
    if category == 'electronics':
        return ['Power Bank', 'Charger']
    if category == 'sports':
        return ['Water Bottle', 'Fitness Band']
    return ['Popular Item']


def recommend(user_prefs):
    results = []

    for product in products:
        score = 0
        reasons = []

        if product['category'] in user_prefs:
            score += 5
            reasons.append(f"interest in {product['category']}")

        if 'gaming' in product.get('tags', []):
            score += 2
            reasons.append("gaming usage")


def recommend(user_prefs):
    results = []

    for product in products:
        score = 0
        reasons = []

        # STRICT MATCH FIRST
        if product['category'] in user_prefs:
            score += 10
            reasons.append(f"matches your interest in {product['category']}")

        # TAG MATCH (secondary)
        for pref in user_prefs:
            if pref in product.get('tags', []):
                score += 3
                reasons.append(f"related to {pref}")

        if score > 0:
            price = product['price']

            if random.choice([True, False]):
                price -= 100
                pricing_note = "Discount Applied"
            else:
                price += 50
                pricing_note = "High Demand"

            results.append({
                'name': product['name'],
                'category': product['category'],
                'price': price,
                'reason': ", ".join(reasons),
                'pricing_note': pricing_note,
                'cross_sell': get_cross_sell(product['category']),
                'confidence': random.randint(85, 98)
            })

    return sorted(results, key=lambda x: -x['confidence'])


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend_page():
    prefs = request.form.getlist('preferences')
    recs = recommend(prefs)
    return render_template('results.html', recs=recs)


if __name__ == '__main__':
    app.run(debug=True)

