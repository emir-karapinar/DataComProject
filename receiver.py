import socket
import algorithms


def start_receiver():
    host = '127.0.0.1'
    port = 9002

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)

    print(f"Client 2 (Receiver) dinliyor: {host}:{port}...")

    while True:
        conn, addr = server_socket.accept()
        print(f"Bağlantı kabul edildi: {addr}")

        try:
            packet = conn.recv(1024).decode()
            if not packet:
                break

            print("-" * 30)
            print(f"Gelen Ham Paket: {packet}")


            try:
                parts = packet.split('|')

                incoming_control = parts[-1]
                method = parts[-2]
                received_data = "|".join(parts[:-2])


                calculated_control = algorithms.get_control_info(received_data, method)

                print(f"Received Data       : {received_data}")
                print(f"Method              : {method}")
                print(f"Sent Check Bits     : {incoming_control}")
                print(f"Computed Check Bits : {calculated_control}")

                if incoming_control == calculated_control:
                    print("Status              : DATA CORRECT ✅")
                else:
                    print("Status              : DATA CORRUPTED ❌")

            except Exception as e:
                print(f"Paket format hatası: {e}")

        except Exception as e:
            print(f"Hata: {e}")
        finally:
            conn.close()


if __name__ == "__main__":
    start_receiver()