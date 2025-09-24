import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sqlalchemy import create_engine, insert, MetaData, Table
from dotenv import load_dotenv
import os
import mysql.connector
from tabulate import tabulate

#Load env.file
load_dotenv()
print('berhasil load env')

def buat_koneksi():
    """Membuat koneksi ke database MySQL menggunakan SQLAlchemy"""
    try:
        user = os.getenv('DB_USER')
        password = os.getenv('DB_PASSWORD') 
        host = 'localhost'
        db_name = 'trading_data_capstone_project'

        # Format connection string: mysql+driver://username:password@host/database
        engine = create_engine(f'mysql+mysqlconnector://{user}:{password}@{host}/{db_name}')
        print("Koneksi ke database berhasil")
        return engine
    except Exception as e:
        print(f"Terjadi error: '{e}'")
        return None



# def read_table(page=1, per_page=5):
#     db = mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="qwerty1234",
#         database="trading_data"
#     )
#     cursor = db.cursor()

#     offset = (page - 1) * per_page
#     query = f"SELECT * FROM trading_data LIMIT {per_page} OFFSET {offset}"
#     cursor.execute(query)
#     result = cursor.fetchall()

#     headers = [i[0] for i in cursor.description]
#     print(f"\n=== TRADING DATA (Page {page}) ===")
#     print(tabulate(result, headers=headers, tablefmt="pretty"))

#     cursor.close()
#     db.close()

# Coba jalanin
# read_table(page=1, per_page=5)  
    

# # 1. Connect ke database
# db = mysql.connector.connect(
#     host="localhost",        # biasanya localhost
#     user="root",             # user MySQL kamu
#     password="qwerty1234",   # ganti dengan password MySQL
#     database="trading_data"  # nama database kamu
# )

# # 2. Buat cursor
# cursor = db.cursor()

# # 3. Eksekusi query contoh
# cursor.execute("SELECT * FROM trading_data")

# # 4. Ambil hasil query
# result = cursor.fetchall()

# # 5. Print hasil
# for row in result:
#     print(row)

# # 6. Tutup koneksi
# cursor.close()
# db.close()


# # def tampilkan_dataframe(koneksi):
# #     """Menampilkan data buah dalam bentuk DataFrame"""
# #     try:
# #         query = "SELECT * FROM trading_data"
# #         df = pd.read_sql(query, koneksi)
        
# #         print("\n=== DATA TRADING ===")
# #         print(df)
# #         return df
# #     except Exception as e:
# #         print(f"Terjadi error: '{e}'")
# #         return None


# def tambah_buah_baru(koneksi):
#     """Menambahkan data buah baru menggunakan SQLAlchemy Core dengan benar"""
#     print("\n=== TAMBAH BUAH BARU ===")
#     try:
#         # Input data dari user
#         nama = input("Masukkan nama buah: ")
#         kategori = input("Masukkan kategori buah: ")
#         harga = int(input("Masukkan harga (Rp): "))
#         stok = int(input("Masukkan jumlah stok: "))
        
#         # Membuat metadata dan merefleksikan tabel
#         metadata = MetaData()
#         fruits_table = Table('fruits', metadata, autoload_with=koneksi)
        
#         # Membuat statement INSERT yang benar
#         stmt = insert(fruits_table).values(
#             name=nama,
#             category=kategori,
#             price=harga,
#             stock=stok
#         )
        
#         # Eksekusi statement
#         with koneksi.connect() as conn:
#             result = conn.execute(stmt)
#             conn.commit()
        
#         print(f"\nBuah '{nama}' berhasil ditambahkan!")
#         print(f"ID buah baru: {result.inserted_primary_key[0]}")
        
#     except ValueError:
#         print("Error: Harga dan stok harus berupa angka")
#     except Exception as e:
#         print(f"Terjadi error database: {e}")

# def hitung_mean(koneksi):
#     """Menghitung nilai mean/rata-rata dari kolom numerik"""
#     try:
#         df = pd.read_sql("SELECT * FROM fruits", koneksi)
#         kolom_numerik = df.select_dtypes(include=['int64', 'float64']).columns
        
#         print("\nKolom numerik yang tersedia:")
#         for i, kolom in enumerate(kolom_numerik, 1):
#             print(f"{i}. {kolom}")
            
#         pilihan = input("Pilih kolom untuk menghitung mean (masukkan angka): ")
        
#         try:
#             kolom_terpilih = kolom_numerik[int(pilihan)-1]
#             nilai_mean = df[kolom_terpilih].mean()
#             print(f"\nNilai rata-rata dari kolom '{kolom_terpilih}': {nilai_mean:.2f}")
#         except (IndexError, ValueError):
#             print("Pilihan tidak valid!")
            
#     except Exception as e:
#         print(f"Terjadi error: '{e}'")

# def tampilkan_visualisasi(koneksi):
#     """Menampilkan visualisasi data berdasarkan kolom yang dipilih"""
#     try:
#         df = pd.read_sql("SELECT * FROM fruits", koneksi)
        
#         print("\nKolom yang tersedia:")
#         for i, kolom in enumerate(df.columns[1:], 1):  # Skip kolom ID
#             print(f"{i}. {kolom}")
            
#         pilihan = input("Pilih kolom untuk visualisasi (masukkan angka): ")
        
#         try:
#             kolom_terpilih = df.columns[1:][int(pilihan)-1]
            
#             plt.figure(figsize=(10, 6))
            
#             if df[kolom_terpilih].dtype == 'object':  # Untuk data kategorikal
#                 print(f"\nDistribusi Kategori pada Kolom '{kolom_terpilih}'")
#                 counts = df[kolom_terpilih].value_counts()
#                 sns.barplot(x=counts.index, y=counts.values)
#                 plt.title(f'Distribusi {kolom_terpilih}')
#                 plt.xticks(rotation=45)
#             else:  # Untuk data numerik
#                 print(f"\nDistribusi Nilai pada Kolom '{kolom_terpilih}'")
#                 sns.histplot(df[kolom_terpilih], kde=True)
#                 plt.title(f'Distribusi {kolom_terpilih}')
                
#             plt.tight_layout()
#             plt.show()
            
#         except (IndexError, ValueError):
#             print("Pilihan tidak valid!")
            
#     except Exception as e:
#         print(f"Terjadi error: '{e}'")

# def cari_buah(koneksi):
#     """Mencari data buah berdasarkan nama"""
#     new_func()

# def new_func():
#     print('Masuk ke fungsi cari_buah()')

# def main():
#     # Membuat koneksi ke database
#     engine = buat_koneksi()
#     if not engine:
#         return
    
#     try:
#         while True:
#             print("\n=== MENU UTAMA ===")
#             print("1. Tampilkan data buah")
#             print("2. Tambah buah baru")
#             print("3. Hitung rata-rata kolom numerik")
#             print("4. Tampilkan visualisasi data")
#             print("5. Cari Buah")
#             print("6. Keluar dari program")
            
#             pilihan = input("Masukkan pilihan Anda (1-5): ")
            
#             if pilihan == "1":
#                 tampilkan_dataframe(engine)
#             elif pilihan == "2":
#                 tambah_buah_baru(engine)
#             elif pilihan == "3":
#                 hitung_mean(engine)
#             elif pilihan == "4":
#                 tampilkan_visualisasi(engine)
#             elif pilihan == "5":
#                 cari_buah(engine)
#             elif pilihan == "6":
#                 print("Terima kasih, program dihentikan.")
#                 break
#             else:
#                 print("Pilihan tidak valid. Silakan masukkan 1-6.")
                
#     finally:
#         # Menutup koneksi database
#         engine.dispose()
#         print("Koneksi database ditutup")

# if __name__ == "__main__":
#     main()