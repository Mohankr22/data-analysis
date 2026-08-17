import os
import joblib

class ModelService:
    def __init__(self, model_path, transform_path):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f'Model file not found: {model_path}')
        if not os.path.exists(transform_path):
            raise FileNotFoundError(f'Transform file not found: {transform_path}')
        self.model = joblib.load(model_path)
        self.transform = joblib.load(transform_path)

    def predict(self, texts):
        # Expect list[str]
        if isinstance(texts, str):
            texts = [texts]
        X = self.transform.transform(texts)
        preds = self.model.predict(X)
        proba = None
        if hasattr(self.model, 'predict_proba'):
            try:
                proba = self.model.predict_proba(X).tolist()
            except Exception:
                proba = None
        return preds.tolist() if hasattr(preds, 'tolist') else list(preds), proba
