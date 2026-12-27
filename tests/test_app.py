import app as site
from app.lambda_handler import handler


def test_home():
    r = site.create_app().test_client().get("/")
    assert r.status_code == 200
    assert "Max Goodman" in r.text


def test_unknown_page():
    r = site.create_app().test_client().get("/nope")
    assert r.status_code == 404
    assert "Page not found" in r.text


def test_resume_link_only_when_file_exists(tmp_path):
    app = site.create_app()
    app.static_folder = str(tmp_path)
    assert "resume.pdf" not in app.test_client().get("/").text
    (tmp_path / "resume.pdf").write_bytes(b"%PDF-")
    assert "resume.pdf" in app.test_client().get("/").text


def test_lambda_event():
    event = {
        "version": "2.0", "rawPath": "/", "rawQueryString": "",
        "headers": {"host": "example.com"}, "isBase64Encoded": False,
        "requestContext": {"http": {"method": "GET", "path": "/",
                                    "sourceIp": "127.0.0.1", "protocol": "HTTP/1.1"}},
    }
    r = handler(event, None)
    assert r["statusCode"] == 200
    assert "Max Goodman" in r["body"]
