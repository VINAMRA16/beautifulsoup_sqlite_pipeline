import sqlite3
import config

def load_to_db(df):
    if df is None or df.empty:
        print("⚠️ Nothing to Load")
        return
    
    try:
        conn = sqlite3.connect(config.DB_NAME)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books(
                id INTEGER PRIMARY KEY,
                title TEXT UNIQUE,
                price REAL
            )
        """)
        
        for _, row in df.iterrows():
            
            sql = """
                INSERT INTO books (title, price)
                VALUES (?, ?)
                ON CONFLICT(title) DO UPDATE SET
                price = excluded.price
            """
            cursor.execute(sql, (row.get('title'), row.get('price')))

        conn.commit()
        print("✅ Data successfully injected!")

    except sqlite3.Error as e:
        print(f"❌ Database Error: {e}")

    finally:
        if 'conn' in locals() and conn:
            cursor.close()
            conn.close()
            print("🔒 Vault locked safely.")