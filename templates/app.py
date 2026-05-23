from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import os

# 取得當前目錄（即 templates/ 所在位置）
current_dir = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__, template_folder=current_dir)
app.config['SECRET_KEY'] = 'your-secret-key'

# 初始化 SocketIO，允許跨域
socketio = SocketIO(
    app, 
    cors_allowed_origins="*",
    async_mode='threading'
)

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on("connect")
def handle_connect():
    print("✓ 用戶已連接")
    emit("message", {"text": "✓ 已連接到伺服器", "is_system": True})

@socketio.on("disconnect")
def handle_disconnect():
    print("✗ 用戶已斷開連接")

@socketio.on("send_message")
def handle_send_message(data):
    print("收到訊息:", data)
    # 轉發給所有連接的客戶端
    emit("receive_message", data, broadcast=True)

if __name__ == "__main__":
    socketio.run(app, debug=True, host="0.0.0.0", port=5001, allow_unsafe_werkzeug=True)