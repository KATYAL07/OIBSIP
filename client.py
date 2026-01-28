import socket
import threading
import tkinter as tk

def receive():
    while True:
        try:
            msg = client.recv(1024).decode('utf-8')
            if msg: listbox.insert(tk.END, "Server: " + msg)
        except: break

def send():
    msg = entry.get()
    client.send(msg.encode('utf-8'))
    listbox.insert(tk.END, "Arnav: " + msg) # Shows "Arnav" in chat log
    entry.delete(0, tk.END)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect(('127.0.0.1', 9999))
except: pass

root = tk.Tk()
root.title("Chat Client - Arnav Katyal") # Personalized Title

listbox = tk.Listbox(root, width=50, height=15)
listbox.pack(pady=10)

entry = tk.Entry(root, width=40)
entry.pack(side=tk.LEFT, padx=10)

tk.Button(root, text="Send", command=send).pack(side=tk.LEFT)

threading.Thread(target=receive, daemon=True).start()
root.mainloop()