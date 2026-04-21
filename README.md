# 📄 Distributed File Conversion Service – Execution Guide

**SRN:** PES2UG24AM131 , PES2UG24AM137, PES2UG24AM134  
**Subject:** Computer Networks Mini-Project

---

## 📌 Project Overview
This project implements a **Distributed Systems** approach to file processing. It allows a client to offload CPU-intensive tasks (converting `.txt` to `.pdf`) to a pool of worker nodes via a centralized Master Server.  

The system also includes a **Real-Time Network Monitor (Dashboard)** to track packet flow and system health.

---

## ✨ Key Features
- **Master-Worker Architecture:** Centralized coordination with distributed execution  
- **Parallel Batch Processing:** Convert multiple files simultaneously using threading  
- **Round-Robin Load Balancing:** Distributes tasks across worker nodes  
- **Fault Tolerance:** Handles unexpected disconnections gracefully  
- **Dual-Protocol Design:**  
  - TCP → Reliable file transfer  
  - UDP → Fast dashboard logging  

---

## 🛠️ Technical Stack
- **Language:** Python 3.17+  
- **Libraries:**  
  - `socket`  
  - `threading`  
  - `fpdf` (PDF generation)  
  - `rich` (Dashboard UI)  

---

## ⚙️ Step-by-Step Setup Instructions

### 1️⃣ Prerequisites
Ensure Python 3 is installed. Then install required libraries:

    pip install fpdf rich

---

### 2️⃣ Folder Structure
Make sure all files are in the same directory:

- `master.py` → Coordinator  
- `worker.py` → File conversion engine  
- `client.py` → User interface  
- `dashboard.py` → Network monitor  

---

### 3️⃣ Execution Procedure (Demo Flow)

Open **five (5) separate terminals** and run in this exact order:

**Terminal 1 (Dashboard / Monitor):**
    python dashboard.py

**Terminal 2 (Master Server):**
    python master.py

**Terminal 3 (Worker 1):**
    python worker.py

**Terminal 4 (Worker 2):**
    python worker.py

**Terminal 5 (Client):**
    python client.py

---

## 🧪 How to Test the Project

### 🔹 Single File Conversion
In the `client.py` terminal:
- Enter a file name (example: `demo.txt`)

**Process Flow:**
1. Client connects to Master  
2. Master assigns task to a Worker  
3. Worker converts `.txt → .pdf`  
4. Output file (`demo.pdf`) is returned  

---

### 🔹 Parallel Batch Conversion
To test load balancing:

1. Keep **two workers running**
2. Enter multiple files:
   
       test1.txt, test2.txt, test3.txt

3. Observe:
   - Workers processing tasks simultaneously  
   - Dashboard showing real-time activity  

---

## 🏗️ System Architecture Details

- **Client ↔ Master (TCP 8000):** File transfer  
- **Master ↔ Worker (TCP 8001):** Task distribution  
- **Master → Dashboard (UDP 9000):** Live monitoring  

---

## ✅ Result & Conclusion
This project demonstrates how distributed systems improve performance and scalability.  

Using **Round-Robin Load Balancing**, tasks are evenly distributed, preventing bottlenecks and improving efficiency in file processing.

---

## 🚀 Future Scope
- AES-256 encryption for secure file transfer  
- Docker-based worker deployment  
- Web-based frontend using MERN stack  