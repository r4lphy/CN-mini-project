import socket
from fpdf import FPDF
import os

# Configuration
MASTER_IP = '127.0.0.1'
WORKER_PORT = 8001

def convert_text_to_pdf(text_data):
    """
    Converts raw bytes into a PDF file, reads the bytes of that PDF,
    and then deletes the local temporary file.
    """
    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        
        # Decode bytes to string, ignoring characters that can't be read
        content = text_data.decode('utf-8', errors='ignore')
        
        # Write content to PDF
        pdf.multi_cell(0, 10, txt=content)
        
        temp_name = "output.pdf"
        pdf.output(temp_name)
        
        # Read the generated PDF bytes to send back to Master
        with open(temp_name, "rb") as f:
            pdf_bytes = f.read()
        
        # CLEANUP: Remove the temporary file so it doesn't clutter the folder
        if os.path.exists(temp_name):
            os.remove(temp_name)
            
        return pdf_bytes
    except Exception as e:
        print(f"[!] Conversion Error: {e}")
        return b"ERROR: Conversion failed"

def start_worker():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        sock.connect((MASTER_IP, WORKER_PORT))
        print(f"[+] Worker registered with Master at {MASTER_IP}:{WORKER_PORT}")
    except ConnectionRefusedError:
        print("[!] Could not connect to Master. Is master.py running?")
        return

    while True:
        try:
            # Receive data from Master (1MB Buffer)
            data = sock.recv(1024 * 1024)
            if not data:
                print("[!] Connection closed by Master.")
                break
                
            print("[*] Received file from Master. Converting...")
            
            # Perform conversion
            pdf_result = convert_text_to_pdf(data)
            
            # Send the PDF bytes back to the Master
            sock.send(pdf_result)
            print("[+] Conversion complete. Result sent to Master.")
            
        except Exception as e:
            print(f"[!] Worker Loop Error: {e}")
            break

    sock.close()

if __name__ == "__main__":
    start_worker()