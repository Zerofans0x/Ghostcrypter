import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import SessionLocal, Base, engine
from src.models import User, License, Build, Preset, APIToken
from src.utils.security import get_password_hash
from datetime import datetime, timedelta
import uuid

def generate_license_key():
    """Generate a unique license key."""
    prefix = "GHK"
    suffix = uuid.uuid4().hex[:12].upper()
    return f"{prefix}-{suffix}"

def setup_database():
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created")

def create_admin_user(db):
    """Create admin user if not exists."""
    admin = db.query(User).filter(User.username == "admin").first()
    if not admin:
        admin = User(
            username="admin",
            email="admin@ghostcrypter.com",
            hashed_password=get_password_hash("admin123"),
            license_key=generate_license_key(),
            quota_total=100,
            quota_used=0
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)
        print(f"✅ Admin user created (Username: admin | Password: admin123)")
    else:
        print(f"   Admin user already exists")
    return admin

def create_test_user(db):
    """Create test user if not exists."""
    test_user = db.query(User).filter(User.username == "testuser").first()
    if not test_user:
        test_user = User(
            username="testuser",
            email="test@ghostcrypter.com",
            hashed_password=get_password_hash("test123"),
            license_key=generate_license_key(),
            quota_total=50,
            quota_used=0
        )
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        print(f"✅ Test user created (Username: testuser | Password: test123)")
    else:
        print(f"   Test user already exists")
    return test_user

def main():
    db = SessionLocal()
    
    try:
        print("🚀 GhostCrypter Setup Starting...")
        print("=" * 50)
        
        # 1. Setup database
        print("\n1️⃣  Setting up database...")
        setup_database()
        
        # 2. Create users
        print("\n2️⃣  Creating users...")
        admin = create_admin_user(db)
        test_user = create_test_user(db)
        
        # 3. Show summary
        print("\n📊 Setup Summary:")
        print(f"   Total Users: {db.query(User).count()}")
        print(f"   Total Builds: {db.query(Build).count()}")
        print(f"   Total Licenses: {db.query(License).count()}")
        
        print("\n📝 Login Credentials:")
        print(f"   Admin:  username=admin  |  password=admin123")
        print(f"   Test:   username=testuser  |  password=test123")
        
        print("\n✅ Setup Complete!")
        
    except Exception as e:
        print(f"\n❌ Setup Error: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    main()
