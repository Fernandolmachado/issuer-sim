from config.settings import BIT_MAPS, FIELD_DEFINITION

class IsoBuilder:
    @staticmethod
    def build(iso: dict) -> str:
        print("RESPONSE")
        print(iso)
        print("")

        return IsoBuilder.build_iso_message(iso)

    @staticmethod
    def build_error(response_code: str, iso: dict) -> str:
        if not iso["mti"]:
            return
        
        iso["mti"] = "0110"         #TODO: mti deve ser condicionando ao mti recebido
        iso["de"][39] = response_code
        
        print("")
        print("RESPONSE ERROR")
        print(iso)
        print("")
        
        return IsoBuilder.build_iso_message(iso)
    
    @staticmethod
    def build_iso_message(iso: dict) -> str:
        mti = iso["mti"]
        data_elements = iso["de"]

        bitmap = IsoBuilder.build_bitmap(data_elements)
        message = mti + bitmap

        for de in sorted(data_elements.keys()):
            value = data_elements[de]            
            field_definition = FIELD_DEFINITION[de]

            # Tratando LLVAR do ex. DE2
            if field_definition["type"] == "LLVAR":
                message += f"{len(value):02d}{value}"   #TODO: Tratar binário e validar tamanho de campo
            elif field_definition["type"] == "LLLVAR":
                message += f"{len(value):03d}{value}"   #TODO: Tratar binário e validar tamanho de campo
            else:
                message += value

        return message

    @staticmethod
    def build_bitmap(data_elements: dict) -> str:
        bit_layout = (64 * BIT_MAPS)
        bits = [0] * bit_layout

        for de in data_elements.keys():
            if de <= bit_layout:
                bits[de - 1] = 1

        bitmap_bin = "".join(str(b) for b in bits)

        bitmap_hex = ""
        for i in range(0, bit_layout, 4):
            bitmap_hex += format(int(bitmap_bin[i:i+4], 2), "X")

        return bitmap_hex