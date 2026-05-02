import threading
import time
import random

# stok awal
stock = 10
tiket_terjual = 0

# jumlah request (bisa ubah ke 100–1000)
JUMLAH_REQUEST = 100

def buy_ticket(request_id):
    global stock, tiket_terjual

    # simulasi user lihat stok
    if stock > 0:
        print(f"[Request-{request_id}] lihat stok: {stock}")

        # delay (biar race condition terjadi)
        time.sleep(random.uniform(0.001, 0.01))

        # proses pembelian
        stock -= 1
        tiket_terjual += 1

        print(f"[Request-{request_id}] BERHASIL beli | Sisa: {stock}")
    else:
        print(f"[Request-{request_id}] GAGAL | Tiket habis")


threads = []

print(f"SIMULASI {JUMLAH_REQUEST} REQUEST TANPA LOCK \n")

# ⏱ START TIMER
start_time = time.time()

# bikin thread sesuai jumlah request
for i in range(1, JUMLAH_REQUEST + 1):
    t = threading.Thread(target=buy_ticket, args=(i,))
    threads.append(t)
    t.start()

# tunggu semua selesai
for t in threads:
    t.join()

# END TIMER
end_time = time.time()

print("\n" + "="*40)
print(f"Total request: {JUMLAH_REQUEST}")
print(f"Tiket terjual: {tiket_terjual}")
print(f"Sisa stok akhir: {stock}")
print(f"Waktu eksekusi: {end_time - start_time:.4f} detik")