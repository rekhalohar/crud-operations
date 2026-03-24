import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()   # ✅ VERY IMPORTANT

def get_connection():
    url = os.getenv("DATABASE_URL")
    print("DB URL:", url)   # 👈 debug line
    return psycopg2.connect(url)