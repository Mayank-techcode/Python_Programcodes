import pandas as pd
import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split

def WinePredictor(Datapath):
    df = pd.read_csv(Datapath)

    print("Dataset Loaded successfully ")
    print(df.head())

    print("Dimensions of Dataset is :", df.shape)

    df.dropna(inplace=True)

    x = df.drop(columns=['Class'])
    y = df['Class']

    scaler = StandardScaler()
    x_scale = scaler.fit_transform(x)

    x_train, x_test, y_train, y_test = train_test_split(x_scale, y, test_size=0.2, random_state=42)

    accuracy_scores = []
    k_range = range(1, 16)

    for k in k_range:
        model = KNeighborsClassifier(n_neighbors=k)
        model.fit(x_train, y_train)
        y_pred = model.predict(x_test)
        accuracy = accuracy_score(y_pred, y_test)

        print("Value of k is :", k)
        print("Accuracy is : ", accuracy*100, "%")
        print()

def main():
    WinePredictor("WinePredictor.csv")

if __name__ == "__main__":
    main()