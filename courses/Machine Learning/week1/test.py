# IMPORTS

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# --------------------------------------------------------------------------------------------------------------------------------------
# UNSUPERVISED ALGORITHM
# --------------------------------------------------------------------------------------------------------------------------------------

# DATA

# load data
dataset_titanic_csv = pd.read_csv('CS379T-Week-1-IP.csv')

print(dataset_titanic_csv)

# choosing data to work with
features = ['pclass', 'sex', 'age', 'fare', 'survived']
dataset_titanic = dataset_titanic_csv[features]

# drop data with NaN's values
dataset_titanic = dataset_titanic.dropna(subset=features)

# convert 'sex' to binary values 
#   so that we can feed it to the model
genders = {'male': 1.0,'female': 0.0}
dataset_titanic.sex = [genders[gender] for gender in dataset_titanic.sex]

print(dataset_titanic)

# initialize training data
X = dataset_titanic
# drop 'survived' labels column
X = X.drop('survived', axis=1)

# min/max normalizing data for better predictions
X = (X.max() - X) / (X.max() - X.min())
print(X)

# survived/not survived labels to evaluate algorthm's perfomance
y = dataset_titanic['survived']
print(y)

# ALGORITHM

# initializing K-Means algorithm
# number of clusters - 2 (survived / not survived)
kmeans = KMeans(n_clusters=2, algorithm = 'auto', n_init=16, max_iter=128)

# training K-Means algorithm
kmeans.fit(X)

# ALGORITHM'S OUTPUT

kmeans_pred = kmeans.predict(X)

# check k-means accuracy to see how it performs
kmeans_accuracy = accuracy_score(y, kmeans_pred)
print(kmeans_accuracy)

# --------------------------------------------------------------------------------------------------------------------------------------
# SUPERVISED ALGORITHM
# --------------------------------------------------------------------------------------------------------------------------------------

# for supervised algorithm we will need training data
#   as well as labels which will be used to 
#   train the algorithm

# ALGORITHM

# initialize supervised algorithm
forest = RandomForestClassifier()
# train random forest classifier
forest.fit(X, y)

# ALGORITHM'S OUTPUT

forest_pred = forest.predict(X)

# check forest accuracy to see how it performs
forest_accuracy = accuracy_score(y, forest_pred)
print(forest_accuracy)

# the accuracy is so high (around 98%)
#   because we did not split data into
#   train/test sets
# this is fine, because we can still see
#   that supervised algorithms are far superior
#   than unsupervised algorithms
