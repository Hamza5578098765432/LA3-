# CI/CD Build Failure Predictor

This project trains a Random Forest model to predict CI/CD build outcomes and runs inference in Docker.

## Local use

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python train.py
docker build -t cicd-build-predictor:latest .
docker compose up --abort-on-container-exit
```

Predictions are written to `test/output/predictions.csv`.

## Credentials

Create Jenkins credentials with ID `dockerhub-credentials` of type **Username with password**. In GitHub, add repository secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN`.
