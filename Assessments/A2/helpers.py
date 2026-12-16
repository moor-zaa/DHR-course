import pandas as pd


def showing_null_percentage(df):
    """
    This function shows the percentage of null values in the dataframe.
    
    Parameters:
    df (pd.DataFrame): The dataframe to analyze.
    
    Returns:
    pd.DataFrame: Dataframe containing columns and their corresponding percentage of null values.
    """
    isna_pct = (df.isna().mean() * 100).round(2).sort_values(ascending=False)
    df_isna = pd.DataFrame({'column_name': isna_pct.index, 'percentage': isna_pct.values})
    return df_isna[df_isna['percentage'] > 0]