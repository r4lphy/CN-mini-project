import socket
import os
import threading

MASTER_IP = '127.0.0.1'
MASTER_PORT = 8000

def convert_file(file_path):
    if not os.path.exists(file_path):
        print(f"[!] {file_path} not found.")
        return

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((MASTER_IP, MASTER_PORT))

        with open(file_path, "rb") as f:
            sock.send(f.read())

        converted_data = sock.recv(1024 * 1024)
        output_name = file_path.replace(".txt", ".pdf")
        
        with open(output_name, "wb") as f:
            f.write(converted_data)
        
        print(f"[+] Finished: {output_name}")
        sock.close()
    except Exception as e:
        print(f"[!] Error on {file_path}: {e}")

def start_parallel_client():
    user_input = input("Enter file paths (comma separated): ")
    file_list = [f.strip() for f in user_input.split(",")]

    threads = []
    for f_path in file_list:
        t = threading.Thread(target=convert_file, args=(f_path,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
    print("[Done] All parallel transfers complete.")

if __name__ == "__main__":
    start_parallel_client()