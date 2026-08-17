from flask import Blueprint, request, current_app, jsonify
from .utils import validate_texts

bp = Blueprint('api', __name__)

@bp.route('/predict', methods=['POST'])
def predict():
    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({'error': 'invalid json'}), 400

    texts = payload.get('texts')
    if not validate_texts(texts):
        return jsonify({'error': 'invalid input, expected list of texts'}), 400

    preds, proba = current_app.model_service.predict(texts)
    response = []
    for text, p in zip(texts, preds):
        response.append({'text': text, 'label': int(p)})
    return jsonify({'predictions': response}), 200
