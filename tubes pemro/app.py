from flask import Flask, render_template,request

app = Flask(__name__)

led_status = "OFF"

@app.route("/")
def home():
    return render_template("index.html", status=led_status)

@app.route("/led")
def led():
    global led_status

    state = request.args.get("state")

    if state == "on":
        led_status = "ON"
    elif state == "off":
        led_status = "OFF"

    return "LED " + led_status

if __name__ == "__main__":
    app.run(debug=True)