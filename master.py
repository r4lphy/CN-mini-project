import socket
import threading
import time

CLIENT_PORT = 8000
WORKER_PORT = 8001
DASHBOARD_PORT = 9000
workers = []
worker_lock = threading.Lock() # Prevents two threads from grabbing the same worker

def send_to_dashboard(event, details, status):
    msg = f"{time.strftime('%H:%M:%S')}|{event}|{details}|{status}"
    ds = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    ds.sendto(msg.encode(), ('127.0.0.1', DASHBOARD_PORT))

def handle_worker_registration():
    ws = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    ws.bind(('0.0.0.0', WORKER_PORT))
    ws.listen(5)
    while True:
        conn, addr = ws.accept()
        with worker_lock:
            workers.append(conn)
        print(f"[+] Worker Added. Total Workers: {len(workers)}")

def handle_client(conn, addr):
    try:
        data = conn.recv(1024 * 1024)
        
        with worker_lock:
            if not workers:
                conn.send(b"ERROR: No workers")
                return
            # Round Robin: Pick the first, then move it to the back
            worker = workers.pop(0)
            workers.append(worker)

        send_to_dashboard("Parallel Task", f"Worker {workers.index(worker)+1} Active", "PROCESSING")
        worker.send(data)
        result = worker.recv(1024 * 1024)
        conn.send(result)
    finally:
        conn.close()

def start():
    threading.Thread(target=handle_worker_registration, daemon=True).start()
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(('0.0.0.0', CLIENT_PORT))
    s.listen(10)
    while True:
        c, a = s.accept()
        threading.Thread(target=handle_client, args=(c, a)).start()

def handle_client(conn, addr):
    try:
        # 1. Connection Log
        send_to_dashboard("Client Connect", f"IP: {addr[0]}", "RECEIVED")
        
        file_data = conn.recv(1024 * 1024)
        send_to_dashboard("File Transfer", f"{len(file_data)} bytes", "SUCCESS")

        with worker_lock:
            if not workers:
                send_to_dashboard("Error", "No workers available", "FAILED")
                conn.send(b"ERROR: No workers")
                return
            
            # Round Robin logic
            worker = workers.pop(0)
            workers.append(worker)
            worker_index = workers.index(worker) + 1

        # 2. Assignment Log (Shows which worker got it)
        send_to_dashboard("Parallel Task", f"Worker {worker_index} Active", "PROCESSING")
        
        worker.send(file_data)
        result = worker.recv(1024 * 1024)
        
        # 3. Completion Log
        send_to_dashboard("Final Delivery", "Sending PDF to Client", "COMPLETED")
        conn.send(result)
        
    except Exception as e:
        send_to_dashboard("System Error", str(e)[:20], "CRASHED")
    finally:
        conn.close()

if __name__ == "__main__":
    start()