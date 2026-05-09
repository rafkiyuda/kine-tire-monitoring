import os
import requests
import zlib
import base64

def generate_plantuml_url(puml_content):
    """Generates a PlantUML server URL for a given puml content."""
    # PlantUML custom encoding
    def encode(data):
        res = ""
        for i in range(0, len(data), 3):
            if i + 2 < len(data):
                res += encode_3bytes(data[i], data[i+1], data[i+2])
            elif i + 1 < len(data):
                res += encode_3bytes(data[i], data[i+1], 0)
            else:
                res += encode_3bytes(data[i], 0, 0)
        return res

    def encode_3bytes(b1, b2, b3):
        c1 = b1 >> 2
        c2 = ((b1 & 0x3) << 4) | (b2 >> 4)
        c3 = ((b2 & 0xF) << 2) | (b3 >> 6)
        c4 = b3 & 0x3F
        res = ""
        for c in [c1, c2, c3, c4]:
            if c < 10: res += chr(48 + c)
            elif c < 36: res += chr(65 + c - 10)
            elif c < 62: res += chr(97 + c - 36)
            elif c == 62: res += "-"
            elif c == 63: res += "_"
        return res

    zlibbed_str = zlib.compress(puml_content.encode('utf-8'))
    compressed_string = zlibbed_str[2:-4]
    return "https://www.plantuml.com/plantuml/png/" + encode(compressed_string)

def main():
    puml_path = "assets/system_flow.puml"
    output_path = "assets/images/system_flow_generated.png"

    if not os.path.exists(puml_path):
        print(f"Error: {puml_path} tidak ditemukan!")
        return

    print(f"Membaca {puml_path}...")
    with open(puml_path, "r") as f:
        puml_content = f.read()

    print("Menghasilkan URL PlantUML...")
    url = generate_plantuml_url(puml_content)
    
    print(f"Mengunduh diagram dari: {url}")
    response = requests.get(url)
    
    if response.status_code == 200:
        with open(output_path, "wb") as f:
            f.write(response.content)
        print(f"Berhasil! Gambar disimpan di: {output_path}")
    else:
        print(f"Gagal mengunduh gambar. Status code: {response.status_code}")

if __name__ == "__main__":
    main()
