
import hashlib
import hmac
import os
import secrets

from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError("JWT_SECRET_KEY is missing from .env")


def generate_otp() -> str:
    """Generate a secure 6-digit OTP."""
    return f"{secrets.randbelow(1_000_000):06d}"


def hash_otp(otp: str) -> str:
    """Store an HMAC hash instead of the original OTP."""
    message = f"researchiq-email-otp:{otp}".encode()

    return hmac.new(
        SECRET_KEY.encode(),
        message,
        hashlib.sha256
    ).hexdigest()


def verify_otp(otp: str, stored_hash: str) -> bool:
    """Securely compare the submitted OTP with its stored hash."""
    return hmac.compare_digest(
        hash_otp(otp),
        stored_hash
    )
