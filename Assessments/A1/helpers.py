import pandas as pd

# %% filtering the dataframe for null values based on the columns
def filtering_null_values(df, columns):
    """
    This function filters the dataframe for null values based on the columns provided.
    
    Parameters:
    df (pd.DataFrame): The dataframe to filter.
    columns (list): List of column names to check for null values.
    
    Returns:
    pd.DataFrame: Filtered dataframe with rows containing null values in the specified columns.
    """
    return df[df[columns].isna() == True]

# %% showing the percentage of null values in the dataframe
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
# %%
