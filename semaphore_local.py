from threading import Semaphore, Thread

stock = 10
semaphore_limit = Semaphore(3)

def buy_ticket(user_id):
    global stock

    with semaphore_limit:
        if stock > 0:
            stock -= 1
            print(f"[SUCCESS] User {user_id} | Sisa: {stock}")
        else:
            print(f"[FAILED] User {user_id} | Habis")

threads = []

for i in range(1, 101):
    t = Thread(target=buy_ticket, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Final stok:", stock)