from flask import Flask
import ssl

app = Flask(__name__)


@app.get("/hello")
def hello():
    return "Hello from Titov Oleg KP-32"


context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.minimum_version = ssl.TLSVersion.TLSv1_2
context.maximum_version = ssl.TLSVersion.TLSv1_2
context.set_ciphers("ECDHE-RSA-AES128-GCM-SHA256:ECDHE-RSA-AES256-GCM-SHA384:AES128-SHA:AES256-SHA")
context.load_cert_chain("localhost+2.pem", "localhost+2-key.pem")

app.run(host="127.0.0.1", port=5000, debug=True, ssl_context=context)