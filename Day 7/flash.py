from flask import Flask, request, render_template_string
from deep_translator import GoogleTranslator

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>English to Tamil Translator</title>
</head>
<body style="font-family: Arial; text-align: center; margin-top: 50px;">
    <h2>English to Tamil Translator</h2>
    <form method="post">
        <textarea name="text" rows="5" cols="50" placeholder="Enter English text"></textarea><br><br>
        <button type="submit">Translate</button>
    </form>
    {% if result %}
        <h3>Tamil Translation:</h3>
        <p style="font-size:20px;">{{ result }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        english_text = request.form["text"]
        result = GoogleTranslator(source='en', target='ta').translate(english_text)
    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(debug=True)