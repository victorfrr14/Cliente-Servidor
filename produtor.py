import socket
import time
import random

HOST = '127.0.0.1'
PORT = 5000

mensagens = ['PEDIDO_A', 'PEDIDO_B', 'PEDIDO_C']

while True:

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    pedido = random.choice(mensagens)
    client.send(pedido.encode())
    print(f'[PRODUTOR] Enviado: {pedido}')
    client.close()
    time.sleep(3)