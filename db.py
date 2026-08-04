import os
import psycopg
from psycopg.rows import dict_row

# Simple .env parser to load environment variables without external libraries
def load_dotenv():
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split("=", 1)
                if len(parts) == 2:
                    key = parts[0].strip()
                    val = parts[1].strip()
                    if val.startswith(('"', "'")) and val.endswith(val[0]):
                        val = val[1:-1]
                    os.environ[key] = val

# Load variables immediately on module import
load_dotenv()

def get_conn_params():
    return {
        "host": os.environ.get("DB_HOST", "localhost"),
        "port": os.environ.get("DB_PORT", "5432"),
        "dbname": os.environ.get("DB_NAME", "week2_python"),
        "user": os.environ.get("DB_USER", "postgres"),
        "password": os.environ.get("DB_PASSWORD", "Admin1234"),
    }

def get_db_connection():
    """
    Creates and returns a connection to the PostgreSQL database.
    Uses dict_row to return query results as dictionaries.
    """
    params = get_conn_params()
    return psycopg.connect(**params, row_factory=dict_row)
