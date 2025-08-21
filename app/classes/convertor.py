import pandas as pd 
from pandas import DataFrame
class Convertor:

    @staticmethod 
    def df_from_list(data:list) -> DataFrame:
        
        return pd.DataFrame(data)
    
    @staticmethod
    def list_from_df(data:pd.DataFrame) -> list:
         
        return data.to_dict(orient="records")
