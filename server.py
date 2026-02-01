import socket
import json
import os

SOCKET_PATH = "/tmp/rpc_socket"

# すでにあれば削除
if os.path.exists(SOCKET_PATH):
    os.remove(SOCKET_PATH)

# --- RPCで使う関数 ---
def reverse(text):
    return text[::-1]

rpc_functions = {
    "reverse": reverse
}

# ソケット作成
server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
server.bind(SOCKET_PATH)
server.listen(1)

print("RPC Server started")

while True:
    conn, _ = server.accept()
    data = conn.recv(1024)

    if not data:
        conn.close()
        continue

    request = json.loads(data.decode())

    method = request["method"]
    params = request["params"]

    func = rpc_functions[method]
    result = func(*params)

    response = {
        "result": result
    }

    conn.send(json.dumps(response).encode())
    conn.close()
