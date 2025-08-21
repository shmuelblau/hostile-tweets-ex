import pandas as pd 
from pandas import DataFrame
class Convertor:

    @staticmethod 
    def df_from_json(data) -> DataFrame:
        return pd.DataFrame(data)
    
    @staticmethod
    def json_from_df(data:pd.DataFrame) :
        return data.to_json()
