import socket
import time

target = input("Enter target IP or host: ")

start = time.time()

print(f"Scanning {target}...\n")

for port in range(1, 301):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.05)

        result = s.connect_ex((target, port))

        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown Service"

            print(f"Port {port} is OPEN ({service})")

        s.close()

    except:
        pass

end = time.time()

print(f"\nScan completed in {round(end-start,2)} seconds")