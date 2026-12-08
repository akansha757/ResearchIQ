
from database import Base, engine
from models.user import User
from models.email_otp import EmailOTP

print("Creating database tables...")

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")
