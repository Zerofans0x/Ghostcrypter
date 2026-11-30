"""
Create a license key. Run from backend/:
    python -m scripts.create_license --builds 100 --days 30
"""
import argparse
import secrets
import sys

sys.path.insert(0, ".")

from src.database import SessionLocal, Base, engine
from src.models import License


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--builds", type=int, default=100, help="Build quota")
    parser.add_argument("--days", type=int, default=30, help="Duration in days")
    args = parser.parse_args()

    key = f"GHOST-{secrets.token_hex(4).upper()}-{secrets.token_hex(4).upper()}"

    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    db.add(License(key=key, builds_quota=args.builds, duration_days=args.days))
    db.commit()
    db.close()

    print(f"✅ License created:")
    print(f"   Key:    {key}")
    print(f"   Builds: {args.builds}")
    print(f"   Days:   {args.days}")


if __name__ == "__main__":
    main()
