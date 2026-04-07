import socketserver

class IsoTcpServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True