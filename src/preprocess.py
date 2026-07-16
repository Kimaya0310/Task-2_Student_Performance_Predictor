import pandas as pd
from sklearn.preprocessing import LabelEncoder


def load_and_preprocess(filepath):

    df = pd.read_csv(filepath, sep=";")

    print(df.head())

    print(df.info())

    print(df.isnull().sum())

    df.drop_duplicates(inplace=True)

    # Encode categorical columns
    categorical = df.select_dtypes(include="object").columns

    encoder = LabelEncoder()

    for col in categorical:
        df[col] = encoder.fit_transform(df[col])

    # Create target variable
    df["Pass"] = (df["G3"] >= 10).astype(int)

    # Selected features
    X = df[
        [
            "studytime",
            "failures",
            "absences",
            "G1",
            "G2",
        ]
    ]

    y = df["Pass"]

    return X, y