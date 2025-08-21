import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

class Processor:
    

    @staticmethod
    def loadnitk():
        nltk.download('vader_lexicon')# Compute sentiment labels

    @staticmethod
    def reset_name(data:pd.DataFrame):
        data["text_original"] = data["Text"]
        data.drop(columns=["Text"])
        return data
    @staticmethod
    def add_rare_word(data:pd.DataFrame):
        data["rarest_word"] = data["Text"].apply(lambda x :Processor.get_rare_word(x))
        return data


    @staticmethod
    def add_emotion(data:pd.DataFrame):
        
        data["sentiment"] = data["Text"].apply(lambda x :Processor.get_emotion(x))
        return data

    @staticmethod
    def add_weapon(data:pd.DataFrame):
        
        data["weapons_detected"] = data["Text"].apply(lambda x :Processor.get_weapon(x))
        return data
    

    @staticmethod
    def get_emotion(text):

        
        score=SentimentIntensityAnalyzer().polarity_scores(text)

        return "positive" if score["compound"] > 0.5 else "negative" if score["compound"] < -0.5 else "neutral"
    
    @staticmethod
    def get_weapon( text:str):
        with open("/app/weapons.txt" , 'r') as f:
            weapons = f.readlines()
        for weapon in weapons:
            if text.find(weapon) != -1:
                return weapon
        return ""

    @staticmethod
    def get_rare_word(text:str):
        t = text.split()
        result ={}
        for i in t:
            if i in result.keys():
                result[i]+=1
            else :
                result[i]=1
        minimum = min(result.values())
        for k , v in result.items():
            if v == minimum :
                return k

        