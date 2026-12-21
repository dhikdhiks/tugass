import mysql.connector
from mysql.connector import Error

def create_connection():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            database='student_db',
            user='root',
            password="123",
            port="3306"
        )
        if conn.is_connected():
            print("Berhasil terhubung ke database mysql")
            return conn
    except Error as e:
        print(f"Gagal terhubung ke databse mysql: {e}")
        return None
    
def main():
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    try:
        insert_query = """
            INSERT INTO students (name, email, age, major, gpa)
            VALUES (%s, %s, %s, %s, %s)
        """
        data_baru = ("Andhika August", "andhika@uty.ac.id", 20, "Sains Data", 3.90)
        cursor.execute(insert_query, data_baru)
        conn.commit()
        print(f"{cursor.rowcount} data berhasil ditambahkan ke tabel students")
        
        cursor.execute("SELECT id, name, email, major, gpa FROM students")
        rows = cursor.fetchall()
        print("\nData mahasiswa:")
        for row in rows:
            print(row)
        
    except Error as e:
        print(f"Terjadi kesalahan saat mengeksekusi query: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
            print("Koneksi ke database mysql ditutup")
            
if __name__ == "__main__":
    main()
