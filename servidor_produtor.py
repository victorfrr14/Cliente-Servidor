import socket
import threading
import time

HOST = '127.0.0.1'
PORT_PRODUTOR = 5000

HOST_SERVIDOR_CONSUMIDOR = '127.0.0.1'
PORT_SERVIDOR_CONSUMIDOR = 6000

buffer_produtor = []
lock = threading.Lock()


def enviar_para_servidor_consumidor():
    while True:
        time.sleep(2)

        lock.acquire()

        if len(buffer_produtor) > 0:
            pedido = buffer_produtor.pop(0)
            lock.release()

            try:
                client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                client.connect((HOST_SERVIDOR_CONSUMIDOR, PORT_SERVIDOR_CONSUMIDOR))

                client.send(pedido.encode())

                print(f'[SERVIDOR PRODUTOR] Pedido enviado: {pedido}')

                client.close()

            except:
                print('[ERRO] Não foi possível enviar para o servidor consumidor')

        else:
            lock.release()


def receber_produtor(conn, addr):
    print(f'[NOVA CONEXÃO PRODUTOR] {addr}')

    while True:
        try:
            data = conn.recv(1024).decode()

            if not data:
                break

            lock.acquire()
            buffer_produtor.append(data)

            print(f'[BUFFER PRODUTOR] {buffer_produtor}')

            lock.release()

        except:
            break

    conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT_PRODUTOR))
server.listen()

print(f'[SERVIDOR PRODUTOR] Rodando na porta {PORT_PRODUTOR}')

thread_envio = threading.Thread(target=enviar_para_servidor_consumidor)
thread_envio.start()

while True:
    conn, addr = server.accept()

    thread = threading.Thread(target=receber_produtor, args=(conn, addr))
    thread.start()