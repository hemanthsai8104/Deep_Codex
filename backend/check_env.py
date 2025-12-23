
import os
from dotenv import load_dotenv
load_dotenv()
secret = os.getenv("SUPABASE_JWT_SECRET")
print(f"Secret is set: {secret is not None and len(secret) > 0}")
