import pandas as pd
import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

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

        accuracy_scores.append(accuracy)

    plt.figure(figsize=(8,5))
    plt.plot(k_range, accuracy_scores, marker = 'o', linestyle = '--')
    plt.title("Accuracy vs K Score")
    plt.xlabel("Value of k")
    plt.ylabel("Accuracy of Model")
    plt.grid(True)
    plt.xticks(k_range)
    plt.show()

    best_k = k_range[accuracy_scores.index(max(accuracy_scores))]
    print("Best Value of K is :", best_k)

    model = KNeighborsClassifier(n_neighbors=best_k)
    model.fit(x_train, y_train)
    y_pred = model.predict(x_test)
    accuracy = accuracy_score(y_pred, y_test)
    print("Final Best Accuracy is :", accuracy*100 , "%")

def main():
    WinePredictor("WinePredictor.csv")

if __name__ == "__main__":
    main()