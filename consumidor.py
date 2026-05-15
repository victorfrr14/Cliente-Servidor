import socket
import time

HOST = '127.0.0.1'
PORT = 6000


while True:

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    client.send('CONSUMIR'.encode())
    resposta = client.recv(1024).decode()
    print(f'[CONSUMIDOR] Recebido: {resposta}')
    client.close()
    time.sleep(5)
