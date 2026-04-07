import socket
import struct

from iso.builder import IsoBuilder

from config.settings import SERVER_HOST, SERVER_PORT, SERVER_DATA_PAYLOAD

iso_map = {
    "mti": "0100",
    "de": {
        2: "4123456789012345",
        3: "000000",
        4: "000000010000",
        7: "0402163030",
        11: "123456",
        41: "TERM001",
        42: "MERCHANT000001",
    }
}

iso_map = {
    "mti": "0100",
    "de": {
        2: "4123456789012345999999999999999",
        3: "000000",
        4: "000000010000",
        7: "0402163030",
        11: "123456",
        41: "TERM001",
        42: "MERCHANT000001",
    }
}

class Client:
    def __init__(self, server_host, server_port):
        self.host = server_host
        self.port = server_port
        
        self.socket = None
        self.data = None
    
    def connect(self):
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((self.host, self.port))
        print(f"\nConnected to {self.host}:{self.port}")
        
    def send(self, msg: str):
        try:
            self.socket.sendall(msg.encode())
        except Exception as e:
            self.socket.sendall(msg)

        print(f"request: {msg}")

    def recv(self, data_payload=2048):
        self.data = self.socket.recv(data_payload).decode()
        print(f"response: {self.data}\n")

    def close(self):
        self.socket.close()

    def run(self, msg):
        payload = msg.encode("ascii")
        length = struct.pack(">H", len(payload))
        frame = length + payload

        self.connect()
        self.send(frame)
        self.recv(SERVER_DATA_PAYLOAD)

if __name__ == "__main__":
    client = Client(SERVER_HOST, SERVER_PORT)
    msg = IsoBuilder.build_iso_message(iso_map)
    client.run(msg)

