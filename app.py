from flask import Flask, render_template, request
from utils.ai_engine import analyze_security_input

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    analysis_result = ""
    user_input = ""

    if request.method == "POST":
        user_input = request.form.get("security_input")
        analysis_result = analyze_security_input(user_input)

    return render_template(
        "index.html",
        analysis_result=analysis_result,
        user_input=user_input
    )


if __name__ == "__main__":
    app.run(debug=True)
    