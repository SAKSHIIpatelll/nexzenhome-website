# seed.py
from app import app, db, User  # Import your app, db, and User model

# Run inside the Flask application context
with app.app_context():
    print("🔄 Resetting the database...")

    # Drop old tables (if any) and recreate fresh tables
    db.drop_all()
    db.create_all()

    # Create default admin user
    admin = User(username="admin", email="admin@example.com")
    admin.set_password("admin123")
    db.session.add(admin)
    db.session.commit()

    print("✅ Database has been reset successfully!")
    print("✅ Admin user created:")
    print("   Username: admin")
    print("   Email: admin@example.com")
    print("   Password: admin123")
