
import pandas as pd
import re

def clean_text_column(df, column_name):
    def clean_text(text):
        if pd.isna(text):
            return []
  
        text = text.lower()
       
        text = re.sub(r'[^a-z\s]', '', text)
     
        tokens = text.split()
        
        return tokens
   
    df[column_name] = df[column_name].apply(clean_text)
    
    return df
