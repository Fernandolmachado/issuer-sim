from server.tcp_server import IsoTcpServer
from server.connection_handler import IsoRequestHandler

from config.settings import SERVER_HOST, SERVER_PORT, SERVER_DATA_PAYLOAD

host = SERVER_HOST
port = SERVER_PORT

def main():
    server = IsoTcpServer((host, port), IsoRequestHandler)

    # Timeout no accept
    server.timeout = 1.0

    print(f"Server running on: {host}:{port}")
    print('')

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("CTRL+C")
    finally:
        server.shutdown()
        server.server_close()
        print("Server stopped")

if __name__ == "__main__":
    main()