from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

# Flask server for emotion detection application.

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def emotion_detector_route():
    # Analyze the text provided and return a formatted response with the top emotion
    text_to_analyze = request.args.get("textToAnalyze")
    result = emotion_detector(text_to_analyze)
    
    if result["dominant_emotion"] is None:
        return "Invalid input. Please provide a valid text to analyze."
    
    return (
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}." 
    )
    
@app.route("/")
def reder_index_page():
    
    # Render the html page for the application.
    
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port = 5000)