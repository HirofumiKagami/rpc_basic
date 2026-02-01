import socket
import json

SOCKET_PATH = "/tmp/rpc_socket"

client = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
client.connect(SOCKET_PATH)

request = {
    "method": "reverse",
    "params": ["hello rpc"]
}

client.send(json.dumps(request).encode())

response = client.recv(1024)
print("Response:", json.loads(response.decode()))

client.close()
