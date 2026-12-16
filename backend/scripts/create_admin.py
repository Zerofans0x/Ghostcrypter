import sys
import os
import hashlib
import random
import secrets

# Add parent directory to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import SessionLocal, Base, engine
from src.models import User, License
from src.utils.security import get_password_hash
from datetime import datetime, timedelta

# First ensure tables exist
from src.models import User, Build, Preset, License, APIToken
Base.metadata.create_all(bind=engine)

def create_license_key(length=32):
    """Generate a random license key."""
    chars = '0123456789ABCDEF'
    return '-'.join(''.join(random.choices(chars, k=4) for _ in range(4)))

def main():
    db = SessionLocal()
    
    try:
        # 1. Check if admin user exists
        admin = db.query(User).filter(User.username == "admin").first()
        
        if not admin:
            print("👤 Creating admin user...")
            
            admin = User(
                username="admin",
                email="admin@ghostcrypter.com",
                hashed_password=get_password_hash("admin123"),  # Default password
                license_key=create_license_key(),
                quota_total=100,
                quota_used=0,
                mfa_enabled=False
            )
            db.add(admin)
            db.commit()
            db.refresh(admin)
            
            print(f"✅ Admin user created")
            print(f"   Username: {admin.username}")
            print(f"   Email: {admin.email}")
            print(f"   Password: admin123")
            print(f"   License Key: {admin.license_key}")
            print(f"   Quota: {admin.quota_total} builds")
        else:
            print(f"👤 Admin user already exists")
            print(f"   License Key: {admin.license_key}")
        
        # 2. Create test license key (for new users)
        test_license = db.query(License).filter(License.key == "TEST-GHKY-2024").first()
        
        if not test_license:
            print("\n🔑 Creating test license key...")
            
            test_license = License(
                key="TEST-GHKY-2024",
                builds_quota=50,
                duration_days=30,
                is_active=True,
                is_used=False
            )
            db.add(test_license)
            db.commit()
            
            print(f"✅ License key created: TEST-GHKY-2024")
            print(f"   Quota: 50 builds")
            print(f"   Duration: 30 days")
        
        # 3. Create test user with the license
        test_user = db.query(User).filter(User.username == "testuser").first()
        
        if not test_user:
            print("\n👤 Creating test user...")
            
            test_user = User(
                username="testuser",
                email="test@ghostcrypter.com",
                hashed_password=get_password_hash("test123"),
                license_key="TEST-GHKY-2024",
                quota_total=50,
                quota_used=0
            )
            db.add(test_user)
            db.commit()
            db.refresh(test_user)
            
            # Link license to user
            test_license.used_by = test_user.id
            test_license.is_used = True
            test_license.activated_at = datetime.utcnow()
            test_license.expires_at = datetime.utcnow() + timedelta(days=30)
            db.commit()
            
            print(f"✅ Test user created")
            print(f"   Username: {test_user.username}")
            print(f"   Password: test123")
            print(f"   License: TEST-GHKY-2024")
        
        # 4. Show all users and licenses
        print("\n📊 Current Users:")
        users = db.query(User).all()
        for u in users:
            print(f"   • {u.username} | License: {u.license_key[:12]}... | Quota: {u.quota_used}/{u.quota_total}")
        
        print("\n🔑 Active Licenses:")
        licenses = db.query(License).filter(License.is_active == True).all()
        for l in licenses:
            used_by = db.query(User).filter(User.id == l.used_by).first()
            user_name = used_by.username if used_by else "Unclaimed"
            print(f"   • {l.key} | Used by: {user_name} | Remaining: {l.builds_quota}")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()
