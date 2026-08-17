import os
import pytest
from spam_prediction.model import ModelService

@pytest.fixture
def model_service(tmp_path, monkeypatch):
    # If model files exist in repo, use them; otherwise, create tiny dummy transformer & model
    model_path = os.environ.get('MODEL_PATH', 'spam_prediction/model.pkl')
    transform_path = os.environ.get('TRANSFORM_PATH', 'spam_prediction/tranform.pkl')

    if not (os.path.exists(model_path) and os.path.exists(transform_path)):
        # create a dummy model & transformer using sklearn
        from sklearn.feature_extraction.text import CountVectorizer
        from sklearn.naive_bayes import MultinomialNB
        import joblib

        vect = CountVectorizer()
        xs = vect.fit_transform(['hello', 'buy now', 'call me'])
        y = [0, 1, 0]
        m = MultinomialNB()
        m.fit(xs, y)
        # write to temporary files
        tm = tmp_path / 'model.pkl'
        tt = tmp_path / 'tranform.pkl'
        joblib.dump(m, tm)
        joblib.dump(vect, tt)
        monkeypatch.setenv('MODEL_PATH', str(tm))
        monkeypatch.setenv('TRANSFORM_PATH', str(tt))
        model_path = str(tm)
        transform_path = str(tt)

    return ModelService(model_path, transform_path)

def test_predict_single(model_service):
    preds, proba = model_service.predict(['Hello, this is not spam'])
    assert isinstance(preds, list)
    assert len(preds) == 1
