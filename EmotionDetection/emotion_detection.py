import requests
import json

def emotion_detector(text_to_analyze):
    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input_json = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, json=input_json, headers=headers)
    
    # If there is a blank statement, then return a status code of 400.
    
    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,            
        }
    
    
    # Convert the response into a dictionary.
    
    formatted_response = json.loads(response.text)
    
    
    # Extract the main emotions and their scores.
    
    emotions = formatted_response["emotionPredictions"][0]["emotion"]
    
    # Find the dominant emotion by comparing the scores of each emotion.
    
    dominant_emotion = max(emotions, key=emotions.get)
    
    return {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"],
        "dominant_emotion": dominant_emotion,        
    }

emotion_detector("I love this new technology.")