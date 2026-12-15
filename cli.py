import socket
import struct

HOST = "127.0.0.1"
PORT = 9876
PASSWORD = "password123"


def create_packet(req_id, packet_type, payload):
    body = payload.encode('utf-8') + b'\x00\x00'
    size = 4 + 4 + len(body)
    return struct.pack(f'<iii{len(body)}s', size, req_id, packet_type, body)


def read_packet(sock):
    size_data = sock.recv(4)
    if not size_data:
        return None, None, ""
    size = struct.unpack('<i', size_data)[0]

    packet_data = sock.recv(size)
    req_id, packet_type = struct.unpack('<ii', packet_data[:8])
    payload = packet_data[8:-2].decode('utf-8', errors='ignore')
    return req_id, packet_type, payload

def run_rcon():
    print(f"Connecting to RCON at {HOST}:{PORT}...")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(5.0)
            sock.connect((HOST, PORT))

            sock.sendall(create_packet(1, 3, PASSWORD))
            req_id, _, _ = read_packet(sock)

            if req_id == -1:
                print("Authentication failed!")
                return

            print("Connected! Type your commands below. (Type 'exit' or 'quit' to stop)\n")

            while True:
                try:
                    cmd = input("RCON> ").strip()

                    if not cmd: continue
                    if cmd.lower() in ['exit', 'quit']: break

                    sock.sendall(create_packet(2, 2, cmd))
                    _, _, response = read_packet(sock)

                    if response:
                        print(response)
                    else:
                        print("(No response from server)")

                except KeyboardInterrupt:
                    print("\nDisconnecting...")
                    break
    except Exception as e:
        print(f"Connection error: {e}")

if __name__ == "__main__":
    run_rcon()
