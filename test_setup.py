"""
Test script to verify DB-MCP setup before connecting to Claude.
Run this to make sure everything is working.
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed."""
    print("\n" + "="*50)
    print("Testing Package Imports...")
    print("="*50)
    
    packages = {
        "mcp": "Model Context Protocol",
        "sqlalchemy": "SQLAlchemy Database Toolkit",
        "dotenv": "Python-dotenv",
        "mysql.connector": "MySQL Connector"
    }
    
    all_good = True
    for package, name in packages.items():
        try:
            __import__(package)
            print(f" {name:30} - Installed")
        except ImportError:
            print(f" {name:30} - MISSING")
            all_good = False
    
    return all_good

def test_config_file():
    """Test if config.json exists."""
    print("\n" + "="*50)
    print("Testing Configuration File...")
    print("="*50)
    
    if os.path.exists("config.json"):
        print(" config.json found")
        return True
    else:
        print("✗ config.json NOT FOUND")
        print("  Create config.json from config.example.json")
        return False

def test_env_file():
    """Test if .env file exists."""
    print("\n" + "="*50)
    print("Testing Environment File...")
    print("="*50)
    
    if os.path.exists(".env"):
        print(" .env file found")
        
        # Load and check variables
        from dotenv import load_dotenv
        load_dotenv()
        
        vars_to_check = [
            "DB_MYSQL_HOST",
            "DB_MYSQL_DB",
            "DB_MYSQL_USER",
            "DB_MYSQL_PASSWORD"
        ]
        
        all_set = True
        for var in vars_to_check:
            value = os.getenv(var)
            if value:
                print(f" {var:20} = {value}")
            else:
                print(f" {var:20} - NOT SET")
                all_set = False
        
        return all_set
    else:
        print(" .env file NOT FOUND")
        print("  Create .env file with your database credentials")
        return False

def test_database_connection():
    """Test if we can connect to the database."""
    print("\n" + "="*50)
    print("Testing Database Connection...")
    print("="*50)
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        import mysql.connector
        
        host = os.getenv("DB_MYSQL_HOST", "localhost")
        database = os.getenv("DB_MYSQL_DB", "")
        user = os.getenv("DB_MYSQL_USER", "root")
        password = os.getenv("DB_MYSQL_PASSWORD", "")
        
        print(f"Connecting to MySQL at {host}...")
        print(f"Database: {database}")
        print(f"User: {user}")
        
        conn = mysql.connector.connect(
            host=host,
            database=database,
            user=user,
            password=password
        )
        
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()
        
        print(f" Connected successfully!")
        print(f" MySQL version: {version[0]}")
        
        # Get table list
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        
        if tables:
            print(f" Found {len(tables)} table(s):")
            for table in tables[:5]:  # Show first 5 tables
                print(f"  - {table[0]}")
            if len(tables) > 5:
                print(f"  ... and {len(tables) - 5} more")
        else:
            print(" Warning: Database has no tables")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"✗ Connection failed: {str(e)}")
        print("\nPossible issues:")
        print("  - MySQL server not running")
        print("  - Wrong credentials in .env file")
        print("  - Database doesn't exist")
        return False

def main():
    """Run all tests."""
    print("\n" + "="*50)
    print("DB-MCP Setup Verification")
    print("="*50)
    
    results = []
    
    results.append(("Package Imports", test_imports()))
    results.append(("Config File", test_config_file()))
    results.append(("Environment File", test_env_file()))
    results.append(("Database Connection", test_database_connection()))
    
    # Summary
    print("\n" + "="*50)
    print("SUMMARY")
    print("="*50)
    
    all_passed = True
    for test_name, passed in results:
        status = " PASS" if passed else "✗ FAIL"
        print(f"{test_name:25} {status}")
        if not passed:
            all_passed = False
    
    print("="*50)
    
    if all_passed:
        print("\n All tests passed! You're ready to run the server.")
        print("\nNext steps:")
        print("1. Run: python -m src.db_mcp.server --config config.json")
        print("2. Configure Claude Desktop (see WINDOWS_SETUP.md)")
        print("3. Restart Claude Desktop")
        return 0
    else:
        print("\n Some tests failed. Please fix the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())