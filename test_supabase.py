from supabase import create_client

url = "YOUR_SUPABASE_URL"
key = "YOUR_SUPABASE_ANON_KEY"

supabase = create_client(url, key)

print(supabase.table("students").select("*").execute())