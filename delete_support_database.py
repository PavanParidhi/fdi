"""Script to delete the Support database"""
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

print("=" * 60)
print("DELETING SUPPORT DATABASE")
print("=" * 60)

try:
    # Connect to postgres database (not Support)
    print("Connecting to postgres database...")
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="postgres",
        user="postgres",
        password="12345"
    )
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    
    cursor = conn.cursor()
    
    # Check if Support database exists
    print("Checking if Support database exists...")
    cursor.execute("SELECT 1 FROM pg_database WHERE datname = 'Support';")
    if cursor.fetchone():
        print("Support database found. Deleting...")
        cursor.execute('DROP DATABASE "Support";')
        print("[SUCCESS] Support database deleted successfully!")
    else:
        print("[INFO] Support database does not exist.")
        
    # Verify deletion
    print("\nVerifying deletion...")
    cursor.execute("SELECT datname FROM pg_database WHERE datistemplate = false ORDER BY datname;")
    databases = cursor.fetchall()
    
    print("Remaining databases:")
    for db in databases:
        db_name = db[0]
        if db_name == 'postgres':
            print(f"  - {db_name} [ACTIVE - HAS YOUR DATA]")
        else:
            print(f"  - {db_name}")
    
    cursor.close()
    conn.close()
    
    print("\n[SUCCESS] Database cleanup completed!")
    print("Your data is safely stored in the 'postgres' database.")
    
except Exception as e:
    print(f"[ERROR] Failed to delete Support database: {e}")
    print("You can manually delete it using pgAdmin:")
    print("1. Right-click on 'Support' database")
    print("2. Select 'Delete/Drop'")
    print("3. Confirm deletion")

print("\n" + "=" * 60)
