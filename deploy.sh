#!/usr/bin/env bash
# Build and deploy the site. Needs the AWS CLI (signed in) and python3 with pip.
set -euo pipefail
cd "$(dirname "$0")"

STACK=maximgoodman-site
AWS_REGION="${AWS_REGION:-$(aws configure get region 2>/dev/null || echo us-east-1)}"
export AWS_REGION
export AWS_DEFAULT_REGION="$AWS_REGION"

PY=python3
[ -x .venv/bin/python ] && PY=.venv/bin/python

echo "Building..."
rm -rf build && mkdir build
# Fetch wheels for Lambda's platform, whatever this machine runs.
"$PY" -m pip install -q --disable-pip-version-check -r requirements.txt -t build \
  --platform manylinux2014_x86_64 --python-version 3.13 --only-binary=:all:
cp -r app build/
find build -name __pycache__ -type d -prune -exec rm -rf {} +
[ "${1:-}" = --build-only ] && exit 0

ACCOUNT=$(aws sts get-caller-identity --query Account --output text)
BUCKET="$STACK-deploy-$ACCOUNT-$AWS_REGION"
if ! aws s3api head-bucket --bucket "$BUCKET" --expected-bucket-owner "$ACCOUNT" 2>/dev/null; then
  echo "Creating deployment bucket $BUCKET..."
  aws s3 mb "s3://$BUCKET"
fi

echo "Deploying..."
aws cloudformation package --template-file template.yaml \
  --s3-bucket "$BUCKET" --output-template-file packaged.yaml >/dev/null
aws cloudformation deploy --template-file packaged.yaml --stack-name "$STACK" \
  --capabilities CAPABILITY_IAM CAPABILITY_AUTO_EXPAND --no-fail-on-empty-changeset \
  --parameter-overrides "DeployedOn=$(date +%F)"
aws cloudformation describe-stacks --stack-name "$STACK" \
  --query "Stacks[0].Outputs[?OutputKey=='Url'].OutputValue" --output text
