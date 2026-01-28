import socket
import threading

def handle_client(client_socket):
    while True:
        try:
            msg = client_socket.recv(1024).decode('utf-8')
            if not msg: break
            print(f"Client: {msg}")
        except: break

def start():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('127.0.0.1', 9999))
    server.listen(1)
    print("Server started...")
    client, addr = server.accept()
    threading.Thread(target=handle_client, args=(client,)).start()
    
    while True:
        msg = input("")
        client.send(msg.encode('utf-8'))

if __name__ == "__main__":
    start()