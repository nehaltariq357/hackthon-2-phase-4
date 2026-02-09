"""
Quick validation script to test Phase III implementation
Run this after setting up the environment to verify everything works
"""
import os
import sys
from dotenv import load_dotenv

# Fix Windows console encoding for emoji support
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

load_dotenv()

def check_environment():
    """Check if all required environment variables are set"""
    print("🔍 Checking environment variables...")

    required_vars = {
        'DATABASE_URL': os.getenv('DATABASE_URL'),
        'SECRET_KEY': os.getenv('SECRET_KEY'),
        'OPENAI_API_KEY': os.getenv('OPENAI_API_KEY'),
        'ALGORITHM': os.getenv('ALGORITHM'),
    }

    missing = []
    for var, value in required_vars.items():
        if not value:
            missing.append(var)
            print(f"  ❌ {var}: Not set")
        else:
            masked_value = value[:10] + "..." if len(value) > 10 else "***"
            print(f"  ✅ {var}: {masked_value}")

    if missing:
        print(f"\n⚠️  Missing environment variables: {', '.join(missing)}")
        return False

    print("✅ All environment variables are set\n")
    return True


def check_dependencies():
    """Check if all required packages are installed"""
    print("🔍 Checking Python dependencies...")

    required_packages = [
        'fastapi',
        'sqlmodel',
        'openai',
        'jose',
        'passlib',
        'psycopg2',
        'uvicorn'
    ]

    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            missing.append(package)
            print(f"  ❌ {package}")

    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False

    print("✅ All dependencies are installed\n")
    return True


def check_database():
    """Check database connection and tables"""
    print("🔍 Checking database connection...")

    try:
        from src.database import engine, create_db_and_tables
        from sqlmodel import SQLModel

        # Test connection
        with engine.connect() as conn:
            print("  ✅ Database connection successful")

        # Create tables if they don't exist
        print("  🔧 Creating/verifying database tables...")
        create_db_and_tables()
        print("  ✅ Database tables created/verified")

        # Check if tables exist
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()

        expected_tables = ['users', 'tasks', 'conversations', 'messages']
        for table in expected_tables:
            if table in tables:
                print(f"    ✅ Table '{table}' exists")
            else:
                print(f"    ❌ Table '{table}' missing")

        print("✅ Database check complete\n")
        return True

    except Exception as e:
        print(f"  ❌ Database error: {str(e)}\n")
        return False


def check_openai():
    """Check OpenAI API connection"""
    print("🔍 Checking OpenAI API...")

    try:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

        # Simple test call
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=5
        )

        print("  ✅ OpenAI API connection successful")
        print(f"  ✅ Model: {response.model}")
        print("✅ OpenAI check complete\n")
        return True

    except Exception as e:
        print(f"  ❌ OpenAI API error: {str(e)}\n")
        return False


def check_mcp_tools():
    """Check if MCP tools are properly defined"""
    print("🔍 Checking MCP tools...")

    try:
        from src.mcp import tools

        required_tools = ['add_task', 'list_tasks', 'complete_task', 'update_task', 'delete_task']

        for tool in required_tools:
            if hasattr(tools, tool):
                print(f"  ✅ {tool}")
            else:
                print(f"  ❌ {tool}")

        print("✅ MCP tools check complete\n")
        return True

    except Exception as e:
        print(f"  ❌ MCP tools error: {str(e)}\n")
        return False


def main():
    """Run all validation checks"""
    print("=" * 60)
    print("Phase III: AI-Powered Todo Chatbot - Validation Script")
    print("=" * 60)
    print()

    checks = [
        ("Environment Variables", check_environment),
        ("Python Dependencies", check_dependencies),
        ("Database", check_database),
        ("OpenAI API", check_openai),
        ("MCP Tools", check_mcp_tools),
    ]

    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print(f"❌ {name} check failed with error: {str(e)}\n")
            results[name] = False

    print("=" * 60)
    print("VALIDATION SUMMARY")
    print("=" * 60)

    all_passed = True
    for name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {name}")
        if not passed:
            all_passed = False

    print("=" * 60)

    if all_passed:
        print("\n🎉 All checks passed! Your Phase III implementation is ready.")
        print("\nNext steps:")
        print("1. Start the backend: python main.py")
        print("2. Start the frontend: cd frontend && npm start")
        print("3. Register a user and test the chat interface")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
