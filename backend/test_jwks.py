
import os
import requests
from dotenv import load_dotenv
load_dotenv()
url = os.getenv("SUPABASE_URL")
if url:
    jwks_url = f"{url.rstrip('/')}/auth/v1/.well-known/jwks.json"
    try:
        res = requests.get(jwks_url)
        print(f"JWKS status: {res.status_code}")
        if res.status_code == 200:
            print(res.json())
        else:
            print(res.text)
    except Exception as e:
        print(f"Error fetching JWKS: {e}")
else:
    print("No SUPABASE_URL")
