import socket
import random
import time


def corrupt_data(text):

    if random.random() > 0.8:
        print("\n" + "=" * 40)
        print("🟢 DURUM: HATA YOK (No Error)")
        print("=" * 40 + "\n")
        return text


    methods = ["BIT_FLIP", "CHAR_SUB", "CHAR_DEL", "CHAR_INS",
               "CHAR_SWAP", "MULTI_BIT_FLIP", "BURST_ERR"]


    method = random.choice(methods)


    print("\n" + "=" * 40)
    print(f"🔴 SEÇİLEN HATA: {method}")
    print("=" * 40)
    # ------------------------------------------------------

    data_list = list(text)
    length = len(data_list)


    if length < 3: return text

    if method == "BIT_FLIP":
        idx = random.randint(0, length - 1)
        char_code = ord(data_list[idx])
        data_list[idx] = chr(char_code ^ 1)
        print(f"-> Detay: {idx}. indeksteki bit ters çevrildi.")

    elif method == "MULTI_BIT_FLIP":
        count = random.randint(2, 3)
        for _ in range(count):
            idx = random.randint(0, length - 1)
            char_code = ord(data_list[idx])
            data_list[idx] = chr(char_code ^ 1)
        print(f"-> Detay: {count} farklı karakterin biti değiştirildi.")

    elif method == "BURST_ERR":
        burst_len = random.randint(3, 5)
        if length > burst_len:
            start_idx = random.randint(0, length - burst_len)
            for i in range(start_idx, start_idx + burst_len):
                data_list[i] = random.choice(['X', '?', '#', '*'])
            print(f"-> Detay: {start_idx} noktasından itibaren {burst_len} karakter bozuldu.")
        else:
            for i in range(length): data_list[i] = '*'
            print("-> Detay: Tüm metin bozuldu.")

    elif method == "CHAR_SUB":
        idx = random.randint(0, length - 1)
        old_char = data_list[idx]
        new_char = chr(random.randint(65, 90))
        data_list[idx] = new_char
        print(f"-> Detay: '{old_char}' harfi '{new_char}' ile değiştirildi.")

    elif method == "CHAR_DEL":
        idx = random.randint(0, length - 1)
        removed = data_list[idx]
        del data_list[idx]
        print(f"-> Detay: '{removed}' harfi silindi.")

    elif method == "CHAR_INS":
        idx = random.randint(0, length)
        data_list.insert(idx, 'X')
        print(f"-> Detay: {idx}. aralığa 'X' harfi eklendi.")

    elif method == "CHAR_SWAP":
        idx = random.randint(0, length - 2)
        data_list[idx], data_list[idx + 1] = data_list[idx + 1], data_list[idx]
        print(f"-> Detay: {idx}. ve {idx + 1}. karakterler yer değiştirdi.")

    return "".join(data_list)


def start_server():
    listen_host = '127.0.0.1'
    listen_port = 9001

    target_host = '127.0.0.1'
    target_port = 9002

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((listen_host, listen_port))
    server_socket.listen(1)

    print(f"Server (Corruptor) Client 1'i dinliyor: {listen_port}...")

    while True:
        conn, addr = server_socket.accept()
        print(f"Client 1 Bağlandı: {addr}")

        try:
            packet = conn.recv(1024).decode()
            if packet:

                parts = packet.split('|')
                control_info = parts[-1]
                method = parts[-2]
                original_data = "|".join(parts[:-2])

                print(f"Gelen Orijinal Veri: {original_data}")


                corrupted_data = corrupt_data(original_data)


                new_packet = f"{corrupted_data}|{method}|{control_info}"


                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as target_socket:
                    try:
                        target_socket.connect((target_host, target_port))
                        target_socket.send(new_packet.encode())
                        print(f"Paket Client 2'ye iletildi: {new_packet}")
                    except ConnectionRefusedError:
                        print("HATA: Client 2 (Receiver) açık değil!")

        except Exception as e:
            print(f"Hata: {e}")
        finally:
            conn.close()


if __name__ == "__main__":
    start_server()