from flask import Flask, render_template, request
import secrets
import string
import webbrowser
from threading import Timer

app = Flask(__name__)

def generate_password(length=12, use_lower=True, use_upper=True, use_digits=True, use_symbols=True):
    if length < 1:
        return ""
    alphabet = ""
    if use_lower:
        alphabet += string.ascii_lowercase
    if use_upper:
        alphabet += string.ascii_uppercase
    if use_digits:
        alphabet += string.digits
    if use_symbols:
        alphabet += "!#$%&()*+,-./:;<=>?@[]^_{|}~"
    if not alphabet:
        return ""

    password_chars = []
    sets = []
    if use_lower:
        sets.append(string.ascii_lowercase)
    if use_upper:
        sets.append(string.ascii_uppercase)
    if use_digits:
        sets.append(string.digits)
    if use_symbols:
        sets.append("!#$%&()*+,-./:;<=>?@[]^_{|}~")

    if length >= len(sets):
        for s in sets:
            password_chars.append(secrets.choice(s))
        for _ in range(length - len(password_chars)):
            password_chars.append(secrets.choice(alphabet))
        secrets.SystemRandom().shuffle(password_chars)
        return "".join(password_chars)
    else:
        return "".join(secrets.choice(alphabet) for _ in range(length))

@app.route("/", methods=["GET", "POST"])
def index():
    generated = None
    params = {
        "length": 12,
        "lower": True,
        "upper": True,
        "digits": True,
        "symbols": True
    }
    if request.method == "POST":
        try:
            length = int(request.form.get("length", 12))
        except ValueError:
            length = 12
        lower = bool(request.form.get("lower"))
        upper = bool(request.form.get("upper"))
        digits = bool(request.form.get("digits"))
        symbols = bool(request.form.get("symbols"))

        params.update({
            "length": length,
            "lower": lower,
            "upper": upper,
            "digits": digits,
            "symbols": symbols
        })
        generated = generate_password(length, lower, upper, digits, symbols)

    return render_template("index.html", password=generated, params=params)

if __name__ == "__main__":
    # Automatically open browser
    def open_browser():
        webbrowser.open_new("http://127.0.0.1:5000")

    Timer(1, open_browser).start()  # wait 1 second for server to start
    app.run(debug=True)
