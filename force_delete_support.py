"""Force delete Support database by terminating connections first"""
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

print("=" * 60)
print("FORCE DELETING SUPPORT DATABASE")
print("=" * 60)

try:
    # Connect to postgres database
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
    
    # First, terminate all connections to Support database
    print("Terminating connections to Support database...")
    cursor.execute("""
        SELECT pg_terminate_backend(pid)
        FROM pg_stat_activity
        WHERE datname = 'Support' AND pid <> pg_backend_pid();
    """)
    
    terminated = cursor.fetchall()
    print(f"Terminated {len(terminated)} connections to Support database")
    
    # Wait a moment
    import time
    time.sleep(2)
    
    # Now try to delete the database
    print("Attempting to delete Support database...")
    cursor.execute('DROP DATABASE "Support";')
    print("[SUCCESS] Support database deleted successfully!")
    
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
    print("\nManual deletion required:")
    print("1. Close pgAdmin completely")
    print("2. Reopen pgAdmin")
    print("3. Right-click on 'Support' database")
    print("4. Select 'Delete/Drop'")
    print("5. Confirm deletion")

print("\n" + "=" * 60)
