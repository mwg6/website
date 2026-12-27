"""Entry point for AWS Lambda: translates API Gateway events to WSGI."""
from apig_wsgi import make_lambda_handler

from app import create_app

handler = make_lambda_handler(create_app())
