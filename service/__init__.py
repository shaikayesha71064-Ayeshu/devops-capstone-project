from flask_talisman import Talisman
from flask_cors import CORS

# Add security headers using Flask-Talisman
talisman = Talisman(
    app,
    content_security_policy={
        "default-src": "'self'",
        "object-src": "'none'"
    },
    frame_options="SAMEORIGIN",
    referrer_policy="strict-origin-when-cross-origin"
)

# Enable Cross-Origin Resource Sharing
CORS(app)
