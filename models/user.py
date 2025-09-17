# models/user.py
from sqlalchemy import func
from werkzeug.security import generate_password_hash, check_password_hash
from bd import db

class User(db.Model):
    __tablename__ = "users"
    __table_args__ = (
        db.UniqueConstraint("email", name="uq_users_email"),
        db.Index("ix_users_email", "email"),
        db.Index("ix_users_active", "is_active"),
    )

    id = db.Column(db.BigInteger, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    phone = db.Column(db.String(30))
    role = db.Column(db.String(20), nullable=False, server_default="USER")  # USER/ADMIN
    is_active = db.Column(db.Boolean, nullable=False, server_default=db.text("true"))
    is_superuser = db.Column(db.Boolean, nullable=False, server_default=db.text("false"))

    last_login_at = db.Column(db.DateTime(timezone=True))
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    failed_login_attempts = db.Column(db.Integer, nullable=False, server_default="0")

    # Helpers de senha
    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<User {self.id} {self.email}>"
