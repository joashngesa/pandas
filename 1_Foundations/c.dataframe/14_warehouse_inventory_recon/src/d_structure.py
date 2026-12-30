import pandas as pd


def verify_structure(raw_data):

    df_data = pd.DataFrame(raw_data)

    # statistical summary
    file_stats = df_data.describe(include="all")

    return df_data, file_stats
