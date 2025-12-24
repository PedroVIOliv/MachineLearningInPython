import pandas as pd


pd.set_option('display.max_columns', None)

def remove_outliers(dataframe, columns):
    """
    Removes outliers from specified columns in a DataFrame using the IQR method.

    Parameters:
    - dataframe (pd.DataFrame): The DataFrame to clean.
    - columns (list): List of column names to check for outliers.

    Returns:
    - pd.DataFrame: DataFrame with outliers removed.
    """
    df_cleaned = dataframe.copy()
    for column in columns:
        Q1 = df_cleaned[column].quantile(0.25)
        Q3 = df_cleaned[column].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df_cleaned = df_cleaned[(df_cleaned[column] >= lower_bound) & (df_cleaned[column] <= upper_bound)]
    return df_cleaned