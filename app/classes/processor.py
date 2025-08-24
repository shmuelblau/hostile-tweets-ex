import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from classes.logger import get_logger

log = get_logger()
class Processor:
    

    @staticmethod
    def loadnitk():
        nltk.download('vader_lexicon')# Compute sentiment labels

    @staticmethod
    def reset_name(data:pd.DataFrame):

        try:
            data["text_original"] = data["Text"]
            data.drop(columns=["Text"])
            log.info("reset name finish")

        except Exception as e:
            log.info("reset name failed")
            log.info(f"type error {e}")
        
        return data
    @staticmethod
    def add_rare_word(data:pd.DataFrame):

        try:
            data["rarest_word"] = data["Text"].apply(lambda x :Processor.get_rare_word(x))
            log.info("add rare word finish")

        except Exception as e:
            log.info("add rare word failed")
            log.info(f"type error {e}")
        
        return data


    @staticmethod
    def add_emotion(data:pd.DataFrame):
        
        try:
            data["sentiment"] = data["Text"].apply(lambda x :Processor.get_emotion(x))
            log.info("add emotion finish")

        except Exception as e:
            log.info("add emotion failed")
            log.info(f"type error {e}")
        
        return data

    @staticmethod
    def add_weapon(data:pd.DataFrame , weapons):
        
        
    
        try:
            data["weapons_detected"] = data["Text"].apply(lambda x :Processor.get_weapon(x , weapons))
            log.info("add weapons_detected")

        except Exception as e:
            log.info("שגג weapons_detected failed")
            log.info(f"type error {e}")
        
        return data
    

    @staticmethod
    def get_emotion(text):

        
        score=SentimentIntensityAnalyzer().polarity_scores(text)

        return "positive" if score["compound"] > 0.5 else "negative" if score["compound"] < -0.5 else "neutral"
    
    @staticmethod
    def get_weapon( text:str , weapons):
       
        for weapon in weapons:
            if weapon.lower() in text.lower():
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

        