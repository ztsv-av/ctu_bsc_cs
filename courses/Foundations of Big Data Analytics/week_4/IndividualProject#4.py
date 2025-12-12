import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import scale
from sklearn.model_selection import train_test_split
from sklearn.model_selection import KFold
from sklearn.neighbors import KNeighborsRegressor
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import mean_squared_error
from math import sqrt
from tensorflow.keras.metrics import Accuracy


# DATASET PREPARATION
dataset_url = url = ("https://archive.ics.uci.edu/ml/machine-learning-databases""/abalone/abalone.data")
abalone = pd.read_csv(url, header=None)

abalone.columns = [
    "Sex", "Length", "Diameter", "Height", "Whole weight", 
    "Shucked weight", "Viscera weight", "Shell weight", "Rings"]
# do not need 'sex' feature for predicting age
abalone = abalone.drop("Sex", axis=1)

rings_values = abalone['Rings'].value_counts()
print('Number of examples for each age: \n' + str(rings_values))
# remove rows where number examples for 'Rings' == 1 (removes 5 rows)
rings_to_remove = [] 
for rings, value in rings_values.items():
    if value == 1:
        abalone = abalone[abalone.Rings != rings]

# ANALYSIS
n, bins, patches = plt.hist(abalone["Rings"], bins=15)
plt.title('Age Distribution across Examples')
plt.show()

correlation_matrix = abalone.corr()
print('Correlation between features: \n' + str(correlation_matrix["Rings"]))

# TRAINING
x = abalone.drop("Rings", axis=1)
x = x.values
y = abalone["Rings"]
y = y.values
y_uniques = np.unique(y)
print('Number of classes: ' + str(len(y_uniques))) # 23

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, random_state=1337, stratify=y)

# define knn model
knn = KNeighborsRegressor()
# create a dictionary of all values we want to test for n_neighbors
param_grid = {
    'n_neighbors': np.arange(1, 51),
    'weights': ['uniform', 'distance']}
# use gridsearch to test all values for n_neighbors
kfold = KFold(n_splits=5, shuffle=True, random_state=1337)
knn_gscv = GridSearchCV(knn, param_grid, cv=kfold)
#fit model to data
knn_gscv.fit(x_train, y_train)

# check top performing n_neighbors value
print('Best Parameters: ' + str(knn_gscv.best_params_))
print('Best Training Accuracy: ' + str(knn_gscv.best_score_))

# predict age for test data and check RMSE metric using best parameters
test_preds_grid = knn_gscv.predict(x_test)
test_mse = mean_squared_error(y_test, test_preds_grid)
test_rmse = sqrt(test_mse)
print('Test RMSE: ' + str(test_rmse))

# calculate accuracy
test_preds_list = [[round(value)] for value in test_preds_grid]
y_test_list = [[value] for value in y_test]
accuracy_metric = Accuracy()
accuracy_metric.update_state(test_preds_list , y_test_list)
accuracy_result = accuracy_metric.result().numpy()
print('Test Accuracy: ' + str(accuracy_result))


# Wine example
wine_data = pd.read_csv('wine.data')
wine_data.columns = ['Class', 'Alcohol', 'Malic acid', 'Ash', 'Alcalinity of ash', 'Magnesium', 'Total phenols', 'Flavanoids', 'Nonflavanoid phenols', 'Proanthocyanins', 'Color intensivity', 'Hue', 'OD280/OD315 of diluted wines', 'Proline']
print(wine_data)

x = wine_data.iloc[:wine_data.shape[0],1:]
x = scale(x)
y = wine_data.iloc[:wine_data.shape[0],:1]
y = y.values.ravel()
y_uniques = np.unique(y)
print('Wine number of classes: ' + str(len(y_uniques))) # 3

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, random_state=1337, stratify=y)

knn = KNeighborsRegressor()

param_grid = {
    'n_neighbors': np.arange(1, 51),
    'weights': ['uniform', 'distance']}
kfold = KFold(n_splits=5, shuffle=True, random_state=1337)
knn_gscv = GridSearchCV(knn, param_grid, cv=kfold)

knn_gscv.fit(x_train, y_train)

test_preds_grid = knn_gscv.predict(x_test)
test_mse = mean_squared_error(y_test, test_preds_grid)
test_rmse = sqrt(test_mse)
print('Wine Test RMSE: ' + str(test_rmse))

# calculate accuracy
test_preds_list = [[round(value)] for value in test_preds_grid]
y_test_list = [[value] for value in y_test]
accuracy_metric = Accuracy()
accuracy_metric.update_state(test_preds_list , y_test_list)
accuracy_result = accuracy_metric.result().numpy()
print('Wine Test Accuracy: ' + str(accuracy_result))
