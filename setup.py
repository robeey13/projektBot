"""
Setup script for CS2 Trade-Up Bot.

This script sets up the development environment and initializes the database.
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors."""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return False


def main():
    """Main setup function."""
    print("CS2 Trade-Up Bot Setup")
    print("=" * 30)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return 1
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing dependencies"):
        print("\nTrying with pip3...")
        if not run_command("pip3 install -r requirements.txt", "Installing dependencies with pip3"):
            return 1
    
    # Create data directory
    os.makedirs("data", exist_ok=True)
    print("✅ Data directory created")
    
    # Create .env file if it doesn't exist
    if not os.path.exists(".env"):
        try:
            import shutil
            shutil.copy(".env.example", ".env")
            print("✅ .env file created from template")
        except Exception as e:
            print(f"⚠️  Could not create .env file: {e}")
    
    # Initialize database
    print("\nInitializing skin database...")
    try:
        from src.api_client import ApiClient, SkinDatabase
        
        api_client = ApiClient()
        skin_db = SkinDatabase()
        skin_db.update_database(api_client)
        
        all_skins = skin_db.get_all_skins()
        print(f"✅ Database initialized with {len(all_skins)} skins")
        skin_db.close()
        
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        print("You can try running 'python scripts/fetch_skins.py' manually later")
    
    print("\n🎉 Setup completed!")
    print("\nNext steps:")
    print("1. Edit .env file to add your API key (if you have one)")
    print("2. Run 'python main.py' to start the bot")
    print("3. Run 'python -m pytest tests/' to run tests")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
