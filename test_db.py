print("🔥 File is running...")

from db import get_connection

try:
    conn = get_connection()
    print("✅ Connected to Supabase DB successfully!")
    conn.close()
except Exception as e:
    print("❌ Connection failed:", e)