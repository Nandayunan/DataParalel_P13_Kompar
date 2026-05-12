import multiprocessing
import time

# Ini adalah SATU tugas utama yang akan dijalankan
def square_number(n):
    """Fungsi untuk memangkatkan angka (Simulasi komputasi)"""
    time.sleep(1) # Simulasi waktu proses
    return f"Angka {n} diproses menjadi {n * n}"

if __name__ == '__main__':
    # Ini adalah DATA yang berbeda-beda
    data_numbers = [1, 2, 3, 4, 5, 6, 7, 8]
    
    print("Memulai Data Parallelism...")
    print(f"Data yang akan diproses: {data_numbers}\n")
    
    start_time = time.time()
    
    # Menggunakan Pool untuk membagi data ke beberapa core CPU sekaligus
    with multiprocessing.Pool() as pool:
        # pool.map akan mengeksekusi fungsi 'square_number' ke setiap elemen di 'data_numbers' secara paralel
        results = pool.map(square_number, data_numbers)
        
    for res in results:
        print(res)
        
    end_time = time.time()
    print(f"\nWaktu eksekusi total: {end_time - start_time:.2f} detik")