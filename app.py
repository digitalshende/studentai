from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# AI Chat API
@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()
    message = data["message"].lower()

    if "html" in message:
        reply = "HTML is used to create web pages."

    elif "css" in message:
        reply = "CSS is used to design web pages."

    elif "javascript" in message:
        reply = "JavaScript makes websites interactive."

    elif "python" in message:
        reply = "Python is a powerful programming language."

    elif "ai" in message:
        reply = "AI means Artificial Intelligence."

    elif "hello" in message:
        reply = "Hello Student 👋"

    elif "bye" in message:
        reply = "Good Bye 😊"

    else:
        reply = "Sorry, I don't know this answer."

    return jsonify({
        "reply": reply
    })


if __name__ == "__main__":
    app.run(debug=True)