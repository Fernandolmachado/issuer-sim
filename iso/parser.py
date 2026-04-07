from config.settings import BIT_MAPS, FIELD_DEFINITION
from exception.parser_exception import IsoParseError

class IsoParser:
    @staticmethod
    def parse(payload: str):
        iso = {
            "mti": None,
            "de": {}
        }

        try:
            iso["mti"] = IsoParser.get_mit(payload)
            bitmap = IsoParser.get_bitmap(payload)
            iso["de"] = IsoParser.get_fields(bitmap, payload, iso)

            return iso
        
        except IsoParseError as e:
            e.partial_iso = iso
            raise e
    
    @staticmethod
    def get_mit(payload: str) -> str:
        return payload[:4]
    
    @staticmethod
    def get_bitmap(payload: str) -> list:
        bitmap_hex = payload[4:(20*BIT_MAPS)]
        bitmap_bin = [bit for c in bitmap_hex for bit in bin(int(c, 16))[2:].zfill(4)]
        return bitmap_bin
    
    @staticmethod
    def get_fields(bitmap: list, payload: str, iso_partial: dict) -> dict:
        data = payload[(20*BIT_MAPS):]
        
        fields = {}
        data_ptr = 0
        for i, bit in enumerate(bitmap):
            de = i + 1
            if bit == '1':
                field_definition = FIELD_DEFINITION[de]

                try:
                    match field_definition["type"]:
                        case "FIXED":
                            field_len = field_definition["len"]
                            fields[de] = data[data_ptr:data_ptr+field_len]
                            data_ptr += field_len

                        case "LLVAR":
                            field_max_len = field_definition["max_len"]
                            field_len = int(data[data_ptr:data_ptr+2])
                            data_ptr += 2

                            if field_len > field_max_len:
                                raise IsoParseError(f"Invalid length, max expected {field_max_len}, received {field_len}", 
                                                    partial_iso={"de": fields},
                                                    field=de,
                                                    stage="field-length")

                            fields[de] = data[data_ptr:data_ptr+field_len]
                            data_ptr += field_len

                        case "LLLVAR":
                            raise NotImplementedError
                        
                except IsoParseError as e:
                    e.partial_iso = {
                        "mti": iso_partial["mti"],
                        "de": fields.copy()
                    }
                    raise e
        
        return fields