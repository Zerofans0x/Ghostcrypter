import sys
import os

# Add parent directory to Python path so 'src' module is found
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.config import Config
from src.database import Base, engine
from src.models import User, APIToken, Build, Preset, License

# Create tables
print('📦 Creating database tables...')
Base.metadata.create_all(bind=engine)

from sqlalchemy import inspect
inspector = inspect(engine)
tables = inspector.get_table_names()

print(f"\u2705 {len(tables)} tables created:")
for table in sorted(tables):
    print(f"   • {table}")

if len(tables) == 0:
    print("\n⚠️  No tables found in database")
else:
    print("\n✅ Database is ready!")
