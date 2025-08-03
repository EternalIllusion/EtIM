from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
import uvicorn, asyncio, websockets

api = FastAPI()
API_PORT = 10091
WS_PORT = 10069
TIMEOUT = 5

html = """
<!DOCTYPE html>
<html>
<head>
<title>Chat</title>
</head>
<body>
<h1>WebSocket Chat</h1>
<form action="" onsubmit="sendMessage(event)">
<input type="text" id="messageText" autocomplete="off"/>
<button>Send</button>
</form>
<ul id='messages'></ul>
<script>
var ws = new WebSocket("ws://localhost:10069/");
ws.onmessage = function(event) {
var messages = document.getElementById('messages')
var message = document.createElement('li')
var content = document.createTextNode(event.data)
message.appendChild(content)
messages.appendChild(message)
};
function sendMessage(event) {
var input = document.getElementById("messageText")
ws.send(input.value)
input.value = ''
event.preventDefault()
}
</script>
</body>
</html>
"""

@api.get("/")
async def get():
    return HTMLResponse(html)

async def ws(websocket, path=''):
    async for message in websocket:
        message = "I got your message: {}".format(message)
        await websocket.send(message)

async def run_api_server():
    config = uvicorn.Config(api, host="0.0.0.0", port=API_PORT, loop="asyncio")
    server = uvicorn.Server(config)
    await server.serve()

async def run_ws_server():
    await websockets.serve(ws, '0.0.0.0', WS_PORT)

if __name__ == "__main__":
    async def main():
        await asyncio.gather(
            run_api_server(),
            run_ws_server()
        )
    asyncio.run(main())