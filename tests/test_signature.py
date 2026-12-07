import hashlib
import hmac
import os
import tempfile

# fake settings, so tests never need your real keys
fake_key = os.path.join(tempfile.gettempdir(), "fake-key.pem")
with open(fake_key, "w") as f:
    f.write("x")

os.environ["GITHUB_APP_ID"] = "1"
os.environ["GITHUB_WEBHOOK_SECRET"] = "secret"
os.environ["GITHUB_PRIVATE_KEY"] = "x"
os.environ["GITHUB_PRIVATE_KEY_PATH"] = fake_key
os.environ["LLM_API_KEY"] = "x"
os.environ["LLM_BASE_URL"] = "http://localhost"

from app.main import verify_signature

def test_valid_and_invalid_signature():
    body = b'{"a": 1}'
    good = "sha256=" + hmac.new(b"secret", body, hashlib.sha256).hexdigest()
    assert verify_signature(body, good)
    assert not verify_signature(body, "sha256=wrong")
    assert not verify_signature(body, None)
