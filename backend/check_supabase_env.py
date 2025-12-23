
import os
from dotenv import load_dotenv
load_dotenv()
vars = ["SUPABASE_URL", "SUPABASE_JWT_SECRET", "VITE_SUPABASE_URL"]
for v in vars:
    val = os.getenv(v)
    print(f"{v}: {'set' if val else 'not set'} (length: {len(val) if val else 0})")
