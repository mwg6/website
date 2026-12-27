# maximgoodman.com

A Flask app that runs on AWS Lambda behind an API Gateway HTTP API.

## Setup (once)

```bash
sudo apt install python3-venv
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
```

## Run locally

```bash
.venv/bin/flask --app app run --debug
```

Open http://localhost:5000. Run the tests with `.venv/bin/python -m pytest`.

## Deploy

```bash
aws login      # when your session has expired
./deploy.sh
```

This prints the app's AWS URL. It uses your AWS CLI default region unless you set `AWS_REGION`.

## Where things go

- Pages: add a route in `app/__init__.py` and a template in `app/templates/`.
- CSS and images: `app/static/`.
- Resume: save it as `app/static/resume.pdf`; the home page then links to it.
- AWS resources: `template.yaml`.

Lambda's disk is temporary, so store data in a database such as DynamoDB, not in local files.
