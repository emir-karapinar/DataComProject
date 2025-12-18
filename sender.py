import socket
import algorithms


def start_sender():
    server_host = '127.0.0.1'
    server_port = 9001

    while True:
        print("\n--- DATA SENDER ---")
        text = input("Gönderilecek Metni Girin (Çıkış için 'exit'): ")
        if text.lower() == 'exit': break

        print("\nHata Tespit Yöntemi Seçin:")
        print("1. Parity (Even)")
        print("2. Parity (Odd)")
        print("3. 2D Parity")
        print("4. CRC32")
        print("5. Hamming Code ")
        print("6. Internet Checksum")

        choice = input("Seçiminiz (1-6): ")

        method_map = {
            '1': "PARITY_EVEN",
            '2': "PARITY_ODD",
            '3': "2D_PARITY",
            '4': "CRC32",
            '5': "HAMMING",
            '6': "CHECKSUM"
        }

        method = method_map.get(choice, "CRC32")


        control_info = algorithms.get_control_info(text, method)


        packet = f"{text}|{method}|{control_info}"


        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((server_host, server_port))
                s.send(packet.encode())
                print(f"Gönderildi: {packet}")
        except ConnectionRefusedError:
            print("HATA: Server (Aracı) açık değil! Lütfen server.py'yi çalıştırın.")


if __name__ == "__main__":
    start_sender()