import socket
import threading

HOST = '127.0.0.1'
PORT = 6000

buffer_consumidor = []
lock = threading.Lock()


def tratar_cliente(conn, addr):
    print(f'[CONEXÃO] {addr}')

    try:
        data = conn.recv(1024).decode()

        # Se for produtor/servidor enviando pedido
        if data.startswith('PEDIDO'):
            lock.acquire()

            buffer_consumidor.append(data)

            print(f'[BUFFER CONSUMIDOR] {buffer_consumidor}')

            lock.release()

            conn.send('Pedido recebido'.encode())

        # Consumidor pedindo item
        elif data == 'CONSUMIR':

            lock.acquire()

            if len(buffer_consumidor) > 0:
                pedido = buffer_consumidor.pop(0)
            else:
                pedido = 'BUFFER VAZIO'

            lock.release()

            conn.send(pedido.encode())

    except:
        pass

    conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f'[SERVIDOR CONSUMIDOR] Rodando na porta {PORT}')

while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=tratar_cliente, args=(conn, addr))
    thread.start()