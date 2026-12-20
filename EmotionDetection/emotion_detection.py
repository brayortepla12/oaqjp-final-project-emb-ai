import requests
import json

def emotion_detector(text_to_analyze):
  url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
  myobj = {
    "raw_document": {
      "text": text_to_analyze
    }
  }
  header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
  response = requests.post(url, json=myobj,headers=header)

  if response.status_code == 200:
    data = response.json()
    score_emotions = data['emotionPredictions'][0]['emotion']
    max_emotion = max(score_emotions, key=score_emotions.get)
    return {
        'anger': score_emotions['anger'],
        'disgust': score_emotions['disgust'],
        'fear': score_emotions['fear'],
        'joy': score_emotions['joy'],
        'sadness': score_emotions['sadness'],
        'dominant_emotion': max_emotion
        }
  elif response.status_code == 400:
    return {
        'anger': None,
        'disgust': None,
        'fear': None,
        'joy': None,
        'sadness': None,
        'dominant_emotion': None
        }
  else:
    return None
  
