import os

from flask_appbuilder.security.manager import AUTH_OAUTH

SECRET_KEY = "mockatoo-proof-secret-key-change-in-production"
SQLALCHEMY_DATABASE_URI = "sqlite:///mockatoo-proof.db"
AUTH_TYPE = AUTH_OAUTH
AUTH_USER_REGISTRATION = True
AUTH_USER_REGISTRATION_ROLE = "Public"

OAUTH_PROVIDERS = []
if os.getenv("APP_ENV") == "test":
    OAUTH_PROVIDERS.append(
        {
            "name": "github",
            "icon": "fa-github",
            "token_key": "access_token",
            "remote_app": {
                "client_id": "mockatoo",
                "client_secret": "mockatoo-secret",
                "api_base_url": "https://app.mockatoo.globalunderdog.com/github/api/v3/",
                "access_token_url": "https://app.mockatoo.globalunderdog.com/github/login/oauth/access_token",
                "authorize_url": "https://app.mockatoo.globalunderdog.com/github/login/oauth/authorize",
                "client_kwargs": {"scope": "read:user user:email"},
            },
        }
    )
