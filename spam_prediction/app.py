import os
import logging
from flask import Flask

from .model import ModelService

def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')

    # config
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY', 'change_this'),
        MODEL_PATH=os.environ.get('MODEL_PATH', 'spam_prediction/model.pkl'),
        TRANSFORM_PATH=os.environ.get('TRANSFORM_PATH', 'spam_prediction/tranform.pkl'),
    )

    # logging
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter('[%(asctime)s] %(levelname)s in %(module)s: %(message)s'))
    app.logger.setLevel(logging.INFO)
    app.logger.addHandler(handler)

    # load model service
    try:
        app.model_service = ModelService(app.config['MODEL_PATH'], app.config['TRANSFORM_PATH'])
        app.logger.info('ModelService loaded')
    except Exception as e:
        app.logger.exception('Failed to load model: %s', e)
        # raise to fail fast in container start
        raise

    # register routes
    from .api import bp as api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    @app.route('/health')
    def health():
        return {'status': 'ok'}, 200

    @app.route('/ready')
    def ready():
        return {'ready': bool(getattr(app, 'model_service', None))}, 200

    return app

# For gunicorn: module: spam_prediction.app:app
try:
    app = create_app()
except Exception:
    # Avoid noisy errors when running static analysis tools without model files present.
    app = None
