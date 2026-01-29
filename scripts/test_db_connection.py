import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

db_url = (
    f"postgresql+psycopg2://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)

engine = create_engine(db_url)

with engine.connect() as conn:
    print("✅ Connected to PostgreSQL successfully!")