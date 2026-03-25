from fastapi import FastAPI
# import socket

app = FastAPI()

@app.get("/ping")
def get_pong():
    # pod_name = socket.gethostname()
    return {
        "message": "Pong!",
        # "pod_host": pod_name
    }