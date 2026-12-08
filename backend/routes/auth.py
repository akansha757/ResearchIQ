
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from models.user import User
from models.email_otp import EmailOTP

from schemas.user import (
    SignupStart,
    OTPVerify,
    SetPassword,
    UserResponse,
    UserLogin,
    TokenResponse,
    UserUpdate,
    PasswordChange
)

from security import (
    hash_password,
    verify_password,
    get_current_user,
    get_db,
    oauth2_scheme
)

from jwt_utils import (
    create_access_token,
    create_signup_token
)

from services.otp_service import (
    generate_otp,
    hash_otp,
    verify_otp
)

from services.email_service import send_otp_email

router = APIRouter(prefix="/auth", tags=["Authentication"])


# STEP 1: REQUEST SIGNUP OTP
@router.post("/signup/request-otp")
def request_signup_otp(
    signup_data: SignupStart,
    db: Session = Depends(get_db)
):
    email = signup_data.email.strip().lower()

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    otp_record = db.query(EmailOTP).filter(
        EmailOTP.email == email
    ).first()

    now = datetime.now(timezone.utc)

    if otp_record:
        if otp_record.created_at and (
            now - otp_record.created_at
        ) < timedelta(seconds=60):
            raise HTTPException(
                status_code=429,
                detail="Please wait before requesting another OTP"
            )

    otp = generate_otp()

    if otp_record:
        otp_record.full_name = signup_data.full_name.strip()
        otp_record.otp_hash = hash_otp(otp)
        otp_record.expires_at = now + timedelta(minutes=5)
        otp_record.attempts = 0
        otp_record.verified_at = None
        otp_record.created_at = now
    else:
        otp_record = EmailOTP(
            full_name=signup_data.full_name.strip(),
            email=email,
            otp_hash=hash_otp(otp),
            expires_at=now + timedelta(minutes=5),
            attempts=0
        )
        db.add(otp_record)

    db.commit()

    try:
        send_otp_email(email, otp)

    except Exception:
        db.delete(otp_record)
        db.commit()

        raise HTTPException(
            status_code=500,
            detail="Unable to send verification email"
        )

    return {
        "message": "OTP sent successfully",
        "expires_in": 300
    }


# STEP 2: VERIFY SIGNUP OTP
@router.post("/signup/verify-otp")
def verify_signup_otp(
    otp_data: OTPVerify,
    db: Session = Depends(get_db)
):
    email = otp_data.email.strip().lower()

    otp_record = db.query(EmailOTP).filter(
        EmailOTP.email == email
    ).first()

    if not otp_record:
        raise HTTPException(
            status_code=404,
            detail="OTP request not found"
        )

    if otp_record.verified_at is not None:
        raise HTTPException(
            status_code=400,
            detail="OTP already verified"
        )

    if otp_record.expires_at <= datetime.now(timezone.utc):
        db.delete(otp_record)
        db.commit()

        raise HTTPException(
            status_code=400,
            detail="OTP has expired. Request a new OTP"
        )

    if otp_record.attempts >= 5:
        raise HTTPException(
            status_code=429,
            detail="Too many incorrect attempts. Request a new OTP"
        )

    if not verify_otp(otp_data.otp, otp_record.otp_hash):
        otp_record.attempts += 1
        db.commit()

        raise HTTPException(
            status_code=400,
            detail="Invalid OTP"
        )

    otp_record.verified_at = datetime.now(timezone.utc)
    db.commit()

    signup_token = create_signup_token(email)

    return {
        "message": "Email verified successfully",
        "signup_token": signup_token
    }


# STEP 3: SET PASSWORD AND CREATE ACCOUNT
@router.post("/signup/set-password", response_model=UserResponse)
def set_signup_password(
    password_data: SetPassword,
    credentials: HTTPAuthorizationCredentials = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    from jwt_utils import verify_access_token

    payload = verify_access_token(credentials.credentials)

    if (
        payload is None
        or payload.get("purpose") != "signup_verification"
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired signup token"
        )

    email = password_data.email.strip().lower()

    if payload.get("sub") != email:
        raise HTTPException(
            status_code=401,
            detail="Email does not match verified account"
        )

    otp_record = db.query(EmailOTP).filter(
        EmailOTP.email == email
    ).first()

    if not otp_record or otp_record.verified_at is None:
        raise HTTPException(
            status_code=400,
            detail="Please verify your email first"
        )

    if otp_record.verified_at < (
        datetime.now(timezone.utc) - timedelta(minutes=10)
    ):
        raise HTTPException(
            status_code=401,
            detail="Signup verification has expired. Request a new OTP"
        )

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        full_name=otp_record.full_name,
        email=email,
        hashed_password=hash_password(password_data.password)
    )

    db.add(new_user)
    db.delete(otp_record)
    db.commit()
    db.refresh(new_user)

    return new_user


# LOGIN API
@router.post("/login", response_model=TokenResponse)
def login_user(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):
    email = user_data.email.strip().lower()

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user or not verify_password(
        user_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# GET CURRENT USER PROFILE
@router.get("/me", response_model=UserResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user


# UPDATE USER PROFILE
@router.put("/me", response_model=UserResponse)
def update_my_profile(
    user_data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    current_user.full_name = user_data.full_name

    db.commit()
    db.refresh(current_user)

    return current_user


# CHANGE PASSWORD
@router.put("/change-password")
def change_password(
    password_data: PasswordChange,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if not verify_password(
        password_data.current_password,
        current_user.hashed_password
    ):
        raise HTTPException(
            status_code=400,
            detail="Current password is incorrect"
        )

    current_user.hashed_password = hash_password(
        password_data.new_password
    )

    db.commit()

    return {
        "message": "Password changed successfully"
    }
