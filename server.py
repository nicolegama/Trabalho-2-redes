import socket
from threading import Thread

class Server:
    Clients = []  # lista dos clientes

    # cria socket TCP IPv4. Aceita max 5 conexoes
    def __init__(self, HOST, PORT):
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.bind((HOST, PORT))  # <-- CORRIGIDO
        self.socket.listen(5)
        print('Servidor esperando pela conexão...')

    # escuta as conexões da thread principal
    def listen(self):
        while True:
            client_socket, address = self.socket.accept()
            print('Conexão de:' + str(address))

            # primeira mensagem é o nome
            client_name = client_socket.recv(1024).decode()
            client = {'client_name': client_name, 'client_socket': client_socket}

            # faz o broadcast que o novo cliente conectou
            self.broadcast_message(client_name, client_name + " entrou no chat!")

            Server.Clients.append(client)
            Thread(target=self.handle_new_client, args=(client,)).start()

    def handle_new_client(self, client):
        client_name = client['client_name']
        client_socket = client['client_socket']
        while True:
            client_message = client_socket.recv(1024).decode()

            if client_message.strip() == client_name + ":tchau" or not client_message.strip():
                self.broadcast_message(client_name, client_name + " deixou o chat!")
                Server.Clients.remove(client)
                client_socket.close()
                break
            else:
                self.broadcast_message(client_name, client_message)

    def broadcast_message(self, sender_name, message):
        for client in self.Clients:
            client_socket = client['client_socket']
            client_name = client['client_name']
            if client_name != sender_name:
                client_socket.send(message.encode())

if __name__ == '__main__':
    server = Server('127.0.0.1', 7632)
    server.listen()
