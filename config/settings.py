# SERVER
SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5000
SERVER_DATA_PAYLOAD = 2048

# ISO
BIT_MAPS = 1
PREFIX_LENGHT = 2   # pode ser 4

ISO_TEST = b'\x00\x10HELLO_WORLD_1234'

FIELD_DEFINITION = {
    2:  {"type": "LLVAR",  "max_len": 19,  "content": "N"},
    3:  {"type": "FIXED",  "len": 6,       "content": "N"},
    4:  {"type": "FIXED",  "len": 12,      "content": "N"},
    7:  {"type": "FIXED",  "len": 10,      "content": "N"},
    11: {"type": "FIXED",  "len": 6,       "content": "N"},
    35: {"type": "LLVAR",  "max_len": 37,  "content": "N"},
    39: {"type": "FIXED",  "len": 2,       "content": "N"},
    41: {"type": "FIXED",  "len": 7,       "content": "AN"},
    42: {"type": "FIXED",  "len": 14,      "content": "AN"},
    55: {"type": "LLLVAR", "max_len": 255, "content": "BINARY"},
}
