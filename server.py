from flask import Flask, render_template, request
from flask import Flask, render_template
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(
    "Emotion Detection"
)

@app.route("/emotionDetector")
def sent_analyzer():
    text_to_analyze = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)

    if response is None:
      return "¡Entrada no válida! Intenta de nuevo."
    else:
      return response

@app.route("/")
def render_index_page():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
