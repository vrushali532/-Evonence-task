import pandas as pd

def handle_missing_income(df):
    skewness = df['income'].skew()
    
    print(f"Skewness: {skewness}")
    if abs(skewness) < 0.5:
        replacement_value = df['income'].median()
        print("Using MEDIAN for replacement:", replacement_value)
    else:
        replacement_value = df['income'].mode()[0]
        print("Using MODE for replacement:", replacement_value)
    df['income'].fillna(replacement_value, inplace=True)
    
    return df