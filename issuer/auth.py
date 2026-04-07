class Auth:
    def process(iso: dict):
        print('')
        print("ISSUER")
        print(iso)
        print('')

        response = iso.copy()

        response["mti"] = '0110'
        response["de"][39] = '00'

        return response