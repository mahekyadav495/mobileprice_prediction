from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return "Mobile price prediction API running"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    features = [[
        data['ram'],
        data['storage'],
        data['battery']
    ]]
    prediction = model.predict(features)[0]
    return jsonify({'prediction': int(prediction)})

if __name__ == '__main__':
    app.run(debug=True)
