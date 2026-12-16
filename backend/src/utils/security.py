import hashlib
import secrets

# BCrypt for password hashing
from passlib.context import CryptContext

# Password hashing context (BCrypt is recommended)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    """Hash a password with BCrypt."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against a hash."""
    return pwd_context.verify(plain_password, hashed_password)


def generate_license_key(length: int = 32) -> str:
    """Generate a secure random license key."""
    chars = '0123456789ABCDEF'
    parts = secrets.token_hex(length // 2)
    # Format as XXXX-XXXX-XXXX-XXXX-XXXX-XXXX-XXXX-XXXX
    return '-'.join(parts[i:i+4] for i in range(0, len(parts), 4))


def generate_reset_token() -> str:
    """Generate a password reset token."""
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    """Hash a token for storage (e.g., reset token)."""
    return hashlib.sha256(token.encode()).hexdigest()
