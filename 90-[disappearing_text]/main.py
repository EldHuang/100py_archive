from flask import Flask, jsonify, render_template, request, redirect, url_for
import string, time

app = Flask(__name__)

keys = ""
keys_color = "#000000"
percent_color = 30

timer_running = False
start_time = 0
TIMEOUT_TIME = 5

def check_timeout(touched_key):
    global timer_running, start_time, keys, keys_color, percent_color

    if timer_running and (len(keys) > 0):
        elapsed = time.perf_counter() - start_time

        # If there isn't any time left
        if time.perf_counter() - start_time > TIMEOUT_TIME:
            keys = "TIME RAN OUT"
            # Turn to red color
            keys_color = "#FF0000"
            timer_running = False

        # If there is still time left
        elif not touched_key:
            percent_color = min(30 + elapsed * 14, 100)
            keys_color = f"hsl(210, 66%, {percent_color}%)"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/status")
def status():
    check_timeout(False)

    return jsonify({
        "keys": keys,
        "keys_color": keys_color
    })

@app.route("/keystroke", methods=["POST"])
def handle_keystroke():
    global keys, timer_running, start_time

    chars = list(
        string.ascii_letters + string.digits + string.punctuation + ' '
    )

    extras = ["CapsLock", "Shift", "Control", "Alt", "Meta"]
    data = request.get_json()
    pressed_key = data.get("key")

    if not timer_running:
        start_time = time.perf_counter()
        timer_running = True
        if keys == "TIME RAN OUT":
            keys = ""
    else:
        check_timeout(True)

        if not timer_running:
            return jsonify({"keys": keys})

    if pressed_key == "Backspace":
        keys = keys[:-1]
    elif pressed_key == "Enter":
        keys += "\n"
    elif pressed_key in extras:
        pass
    elif pressed_key == "Tab":
        keys += "    "
    elif pressed_key in chars:
        keys += pressed_key
    start_time = time.perf_counter()

    return jsonify({"keys": keys})

@app.route("/restart", methods=["POST"])
def restart():
    global keys, keys_color, percent_color
    global timer_running, start_time

    keys = ""
    keys_color = "#000000"
    percent_color = 30
    timer_running = False
    start_time = 0

    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(debug=True, port=3333)
