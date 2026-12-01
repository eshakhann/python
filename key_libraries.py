#---Python Key Libraries---

#---------- NUMPY ----------

import numpy as np

arr = np.array([1,2,3])
print("Array:", arr)

seq = np.arange(0, 10, 2)  # [0 2 4 6 8]
print("Arrange:", seq)

reshaped = np.arange(6).reshape(2,3)
print("Reshaped:\n", reshaped)

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Dot product:", np.dot(a, b))   # 1*4 + 2*5 + 3*6 = 32
print("Vectorized math:", a * 2 + b)


#---------- PANDAS ----------

import pandas as pd 
import numpy as np

# Create a small dataset (instead of reading a file)
df = pd.DataFrame({
    "name": ["Ali", "Sara", "Ahmed", "Zoya"],
    "age": [25, 32, np.nan, 28],
    "salary": [50000, 64000, 58000, np.nan]
})
df.to_csv("data.csv", index = False)

df = pd.read_csv("data.csv")
print(df.head())
print(df.describe())
print(df.isnull())

print(df.dropna())          # remove rows with missing values
print(df.fillna(0))         # fill missing values with 0
print(df[df["age"] > 26])   # filter rows


#---------- MATPLOTLIB ----------.

import matplotlib.pyplot as plt
import numpy as np

months = [1, 2, 3, 4, 5, 6]
sales = [100, 120, 90, 150, 170, 160]

# Line plot
plt.plot(months, sales)
plt.title("Sales Over Time")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

# Histogram
values = np.random.randn(500)
plt.hist(values, bins=20)
plt.title("Histogram")
plt.show()

# Scatter plot
x = np.random.rand(50)
y = x + np.random.rand(50) * 0.3
plt.scatter(x, y)
plt.title("Scatter Plot")
plt.show()

#---------- SCIKIT-LEARN (sklearn) ----------.

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

y_preds = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_preds))


#---------- TensorFlow(Keras) ----------.

import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split
# Dummy binary classification data
X = np.random.rand(500, 4)
y = (X.sum(axis=1) > 2).astype(int)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = tf.keras.models.Sequential()
model.add(tf.keras.layers.Dense(64, activation='relu', input_shape=(4,)))
model.add(tf.keras.layers.Dense(1, activation='sigmoid'))
model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])
model.fit(X_train, y_train, epochs=10, verbose=1)
loss, acc = model.evaluate(X_test, y_test)
print("Test accuracy:", acc)
new_data = np.random.rand(3, 4)
print("Predictions:", model.predict(new_data))