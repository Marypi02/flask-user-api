from flask import Flask
from auth_routes import auth_bp
from user_routes import user_bp

app = Flask(__name__)
app.secret_key = b'c\x1f`n\xf8\xfb\x11\x0e\xe8\xe9\x1b\xee\xfc\x8a\xec\xe0'

# Registriamo i blueprint
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)

if __name__ == "__main__":
    app.run(ssl_context=(r'C:\Users\MariapiaSorrentino\openSSL_certs\cert.pem',
            r'C:\Users\MariapiaSorrentino\openSSL_certs\key.pem'), debug=True, port=5001)
