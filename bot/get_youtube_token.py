"""
Bir marta ishga tushiriladigan skript: YouTube uchun refresh token oladi.

Ishlatish:
  1. Google Cloud'da OAuth "Desktop app" client yarating.
  2. Shu skriptni ishga tushiring:
       YOUTUBE_CLIENT_ID=... YOUTUBE_CLIENT_SECRET=... python get_youtube_token.py
  3. Chiqqan havolani brauzerda oching, kanal akkauntingiz bilan ruxsat bering.
  4. Brauzer "localhost" sahifasiga o'tadi (sahifa ochilmasligi mumkin, bu normal).
     Manzil qatoridagi to'liq URL'ni nusxalab, terminalga yopishtiring.
  5. Chiqqan YOUTUBE_REFRESH_TOKEN ni serverdagi muhit o'zgaruvchisiga qo'ying.
"""

import os
import sys
from urllib.parse import urlparse, parse_qs

from google_auth_oauthlib.flow import Flow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
REDIRECT_URI = "http://localhost"


def main() -> None:
    client_id = os.environ.get("YOUTUBE_CLIENT_ID")
    client_secret = os.environ.get("YOUTUBE_CLIENT_SECRET")
    if not client_id or not client_secret:
        sys.exit("YOUTUBE_CLIENT_ID va YOUTUBE_CLIENT_SECRET muhit o'zgaruvchilari kerak.")

    flow = Flow.from_client_config(
        {
            "installed": {
                "client_id": client_id,
                "client_secret": client_secret,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [REDIRECT_URI],
            }
        },
        scopes=SCOPES,
        redirect_uri=REDIRECT_URI,
    )

    auth_url, _ = flow.authorization_url(
        access_type="offline", prompt="consent", include_granted_scopes="true"
    )
    print("\n1) Quyidagi havolani brauzerda oching:\n")
    print(auth_url)
    print("\n2) Ruxsat bergach, manzil qatoridagi to'liq URL'ni shu yerga yopishtiring:\n")
    redirected = input("URL: ").strip()

    code = parse_qs(urlparse(redirected).query).get("code", [None])[0]
    if not code:
        sys.exit("URL ichida 'code' topilmadi.")

    flow.fetch_token(code=code)
    creds = flow.credentials
    if not creds.refresh_token:
        sys.exit("Refresh token qaytmadi. Ruxsatni qayta bering (prompt=consent).")

    print("\nYOUTUBE_REFRESH_TOKEN=" + creds.refresh_token)
    print("\nBu tokenni maxfiy saqlang.")


if __name__ == "__main__":
    main()
