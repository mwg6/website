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
./deploy.sh          # demo URL
./deploy.sh --prod   # https://maximgoodman.com
```

Without `--prod`, the live site is not touched. Demo and prod are separate stacks (`maximgoodman-site` and `maximgoodman-site-prod`). The script prints the stack's AWS URL. It uses your AWS CLI default region unless you set `AWS_REGION`.

## Domain

`maximgoodman.com` is served by CloudFront distribution `E1MIKLRF2PJOPV`, which is managed by hand, not by `template.yaml`. Its origin is the prod stack's API over HTTPS, with no default root object, the `CachingDisabled` cache policy and the `AllViewerExceptHostHeader` origin request policy. If the prod stack is ever deleted and recreated, its API URL changes and the origin must be updated.

## Where things go

- Pages: add a route in `app/__init__.py` and a template in `app/templates/`.
- CSS and images: `app/static/`.
- Resume: save it as `app/static/resume.pdf`; the home page then links to it.
- AWS resources: `template.yaml`.

Lambda's disk is temporary, so store data in a database such as DynamoDB, not in local files.
