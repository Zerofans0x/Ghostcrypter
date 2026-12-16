import argparse
import secrets
import sys
import os
from datetime import datetime, timedelta  # ← ADDED timedelta import

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import SessionLocal, Base, engine
from src.models import License


def main():
    parser = argparse.ArgumentParser(description="Create a new license key")
    parser.add_argument("--builds", type=int, default=100, help="Build quota")
    parser.add_argument("--days", type=int, default=30, help="Duration in days")
    args = parser.parse_args()

    key = f"GHOST-{secrets.token_hex(4).upper()}-{secrets.token_hex(4).upper()}"

    print("📦 Creating license...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        new_license = License(
            key=key,
            builds_quota=args.builds,
            duration_days=args.days,
            is_active=True,
            is_used=False
        )
        db.add(new_license)
        db.commit()
        db.refresh(new_license)
        
        print(f"\n{'✅ License created!':^50}")
        print(f"   Key:        {key}")
        print(f"   Builds:     {args.builds}")
        print(f"   Days:       {args.days}")
        print(f"   Created:    {new_license.created_at}")
        print(f"   Used By:    {'No one yet' if not new_license.used_by else 'Someone'}")
        print(f"\n📝 You can now use this key for user registration.")
        print(f"⏰ Valid until: {new_license.created_at + timedelta(days=args.days)}")
        print(f"\n{'='*50}\n")
        
    except Exception as e:
        print(f"\n❌ Error creating license: {e}")
        import traceback
        traceback.print_exc()  # Show full traceback
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()
