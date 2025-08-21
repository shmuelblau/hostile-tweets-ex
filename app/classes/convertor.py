import pandas as pd 

class Convertor:

    @staticmethod 
    def df_from_json(data):
        return pd.DataFrame(data)
    
    @staticmethod
    def json_from_df(data:pd.DataFrame):
        return data.to_json()
