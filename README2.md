# 📡 Distributed File Conversion Service

## 🧾 Project Title
**CN Orange Level Problem – Distributed File Conversion Service**

---

## 👥 Team Members
- **Ralph Ethan D’souza** (PES2UG24AM131)  
- **Rishaan Deen** (PES2UG24AM134)  
- **Rohit R** (PES2UG24AM137)  

---

## 📌 Abstract
This mini project focuses on the development of a scalable network-based utility that offloads intensive file processing tasks from a single machine to a cluster of nodes.  

The primary aim of this project is to implement a **client-server architecture** where file conversion requests (specifically `.txt` to `.pdf`) are distributed across multiple worker nodes to reduce processing time.  

The project is centered on **distributed systems design**, utilizing **socket programming** and **load-balancing principles** to efficiently handle concurrent file transformations.

---

## 🎯 Objectives

### Objective 1
Design a centralized **Coordinator (Server)** capable of:
- Receiving file upload requests from clients  
- Managing a queue of conversion tasks  

### Objective 2
Implement **Worker Nodes** that:
- Register with the server  
- Perform file conversion using appropriate libraries  
- Return processed files to the server  

### Objective 3
Ensure system reliability through:
- Basic **fault tolerance**  
- **Load balancing** by tracking worker availability  
- Reassigning tasks if a worker node disconnects  

---

## ⚙️ Key Features
- Distributed file processing  
- Client-server architecture  
- Concurrent task handling  
- Load balancing across worker nodes  
- Fault tolerance with task reassignment  

---

## 🏗️ System Architecture (Overview)

    Client → Server (Coordinator) → Worker Nodes
                    ↓
             Task Queue Management
                    ↓
          Processed File Returned

---

## 🚀 Technologies Used
- Socket Programming  
- Distributed Systems Concepts  
- File Handling Libraries (for PDF conversion)  
- Networking Protocols  

---

## 📂 Use Case
This system is useful in scenarios where:
- File processing is computationally expensive  
- Multiple requests need to be handled simultaneously  
- Scalability and efficiency are required  