# reset_db.py
import os

# Delete the old database
if os.path.exists('portfolio.db'):
    os.remove('portfolio.db')
    print("✓ Old database deleted!")
else:
    print("No existing database found (that's okay!)")

print("\nNow run: python app.py")
print("This will create a fresh database with the correct structure.")