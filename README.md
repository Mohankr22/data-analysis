# Spam Prediction - Production Refactor

This folder contains a refactored minimal Flask application structure, Dockerfile, docker-compose and GitHub Actions CI.

- `spam_prediction/` : package with app factory, api, model loader and utils
- `Dockerfile` : production-ready Dockerfile (non-root user, pinned deps)
- `docker-compose.yml` : local compose to run the service
- `.github/workflows/ci.yml` : basic CI to run tests
- `requirements.txt` : pinned dependencies
- `tests/` : contains a test that will create a small dummy model if no model files are present

To run locally (assuming you have model.pkl and tranform.pkl in `spam_prediction/`):
```bash
docker-compose up --build
```

If you don't have the model files, tests will still pass because the test fixture creates a simple dummy model.
