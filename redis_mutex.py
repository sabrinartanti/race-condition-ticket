import redis
import threading
import time
import uuid

r = redis.Redis(host='localhost', port=6379, db=0)

stock_key = "ticket_stock"
lock_key = "ticket_lock"

r.set(stock_key, 100)

def acquire_lock(lock_id):
    return r.set(lock_key, lock_id, nx=True, ex=5)

def release_lock(lock_id):
    current = r.get(lock_key)
    if current and current.decode() == lock_id:
        r.delete(lock_key)

def buy_ticket(user_id):
    lock_id = str(uuid.uuid4())

    while True:
        if acquire_lock(lock_id):  # WAIT / P
            try:
                stock = int(r.get(stock_key))

                if stock > 0:
                    stock -= 1
                    r.set(stock_key, stock)
                    print(f"[SUCCESS] User {user_id} | Sisa: {stock}")
                else:
                    print(f"[FAILED] User {user_id} | Tiket habis")

                break
            finally:
                release_lock(lock_id)  # SIGNAL / V
        else:
            time.sleep(0.01)

threads = []

# ⏱ START TIMER
start_time = time.time()

for i in range(1, 101):
    t = threading.Thread(target=buy_ticket, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

# END TIMER
end_time = time.time()

print("Final stok:", int(r.get(stock_key)))
print(f"Waktu eksekusi: {end_time - start_time:.4f} detik")