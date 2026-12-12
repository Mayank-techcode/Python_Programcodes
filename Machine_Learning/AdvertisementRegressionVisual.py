import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

def MarvellousAdvertise(Datapath):
    df = pd.read_csv(Datapath)

    print("Dataset Sample is : ")
    print(df.head())

    print("\tClean the Dataset")
    df.drop(columns = ['Unnamed: 0'], inplace= True)

    print("Updated Dataset is : ")
    print(df.head())

    print("Missing Values in each column")
    print(df.isnull().sum())

    print("Statistical Summary :")
    print(df.describe())

    print("Correlation Matrix")
    print(df.corr())

    plt.figure(figsize=(10, 5))
    sns.heatmap(df.corr(), annot=True, cmap = 'coolwarm')
    plt.title("Marvellous Correlation Heatmap")
    plt.show()

    sns.pairplot(df)
    plt.suptitle("PairPlot of Features", y = 1.02)
    plt.show()

def main():
    MarvellousAdvertise("Advertising.csv")

if __name__ == "__main__":
    main()