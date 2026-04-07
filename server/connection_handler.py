import socketserver
import struct

from config.settings import PREFIX_LENGHT
from iso.parser import IsoParser
from iso.builder import IsoBuilder
from issuer.auth import Auth
from exception.parser_exception import IsoParseError

class IsoRequestHandler(socketserver.BaseRequestHandler):
    def handle(self):
        try:
            payload = self.read_iso_frame()
            if not payload:
                return

            iso = IsoParser.parse(payload)
            response_dict = Auth.process(iso)
            response = IsoBuilder.build(response_dict)

        except IsoParseError as e:
            response = IsoBuilder.build_error("30", e.partial_iso)  # format error
            if not response:
                return
            
        except Exception as e:
            print(f"System malfunction: {e}")
            if iso: 
                response = IsoBuilder.build_error("96", iso)
            else: 
                return

        self.send_iso_frame(response)
    
    def read_iso_frame(self) -> str:
        raw_len = self._recv_exact(PREFIX_LENGHT)
        if not raw_len:
            return # early error, do not respond
        
        msg_len = struct.unpack(">H", raw_len)[0]
        payload = self._recv_exact(msg_len)
        payload = payload.decode("ascii")
        
        print(f"ISO RECEIVED")
        print(f"Length (dec): {msg_len}")
        print(f"Length (hex): {raw_len.hex().upper()}")
        print(f"Payload     : {payload}")

        return payload

    def send_iso_frame(self, iso_message: str) -> None:
        payload = iso_message.encode("ascii")
        header = struct.pack(">H", len(payload))
        self.request.sendall(header + payload)

        print(f"ISO SENDED")
        print(f"Length (dec): {len(payload)}")
        print(f"Length (hex): {header.hex().upper()}")
        print(f"Payload     : {iso_message}")
        print("")

    def _recv_exact(self, size: int) -> bytes:
        data = b''
        while len(data) < size:
            chunk = self.request.recv(size - len(data))
            if not chunk:
                return None  # conexão fechada pelo cliente
            data += chunk

        return data
