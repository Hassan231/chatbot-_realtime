from flask import Flask, render_template
from flask_socketio import SocketIO
from datetime import datetime

app = Flask(__name__)
app.config["SECRET_KEY"] = "chatbot_secret_key"

socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")


@app.route("/")
def home():
    return """
    <h2>Realtime Chatbot System</h2>
    <a href="/sender">Open Sender Interface</a><br><br>
    <a href="/reciever">Open reciever Interface</a>
    """


@app.route("/sender")
def sender():
    return render_template("sender.html")


@app.route("/reciever")
def reciever():
    return render_template("reciever.html")


# Sender message receive karega aur sab clients ko bhej dega
@socketio.on("sender_message")
def sender_message(data):
    message = data.get("message", "").strip()

    if message == "":
        return

    current_time = datetime.now().strftime("%I:%M %p")

    socketio.emit("new_message", {
        "from": "Sender",
        "message": message,
        "time": current_time
    })


# reciever reply receive karega aur sab clients ko bhej dega
@socketio.on("reciever_message")
def reciever_message(data):
    message = data.get("message", "").strip()

    if message == "":
        return

    current_time = datetime.now().strftime("%I:%M %p")

    socketio.emit("new_message", {
        "from": "reciever",
        "message": message,
        "time": current_time
    })


if __name__ == "__main__":
    print("Server running at: http://127.0.0.1:5000")

    socketio.run(
        app,
        host="127.0.0.1",
        port=5000,
        debug=True,
        allow_unsafe_werkzeug=True
    )