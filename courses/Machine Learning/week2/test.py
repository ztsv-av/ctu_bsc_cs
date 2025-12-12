import pandas as pd #bring in pandas library
import numpy as np #Bring in Num Py library 'Numpy'
import matplotlib.pyplot as plt # Import plotter from MatPlotLibrary
import ast

#importing datasets from scikit-learn
from sklearn import datasets, linear_model
from sklearn.ensemble import RandomForestClassifier

# Import data from local csv
cols2skip = [1,2,3] # skip columns for Indicators Country Code, Name,and Indicator Code as not useful.
df = pd.read_csv('API_SP.DYN.IMRT.FE.IN_DS2_en_csv_v2_2253793.csv', skiprows=3, usecols=[i for i in range(64) if i not in cols2skip],index_col=0)
df = df.apply (pd.to_numeric, errors='coerce') #applies forced numeric conversion to numeric entries of the dataet
df = df.dropna() #Remove rows with NaN values
pd.set_option('display.max_rows', df.shape[0]+1)#pandas option show all rows not just head and tail
#pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None) #Increase the output window size to the size of the complete dataframe

test= df.iloc[6] #Get the years and data for specified row
#z=test.drop([], axis=1)
years = df.columns.values
years_int = np.array([ast.literal_eval(year) for year in years])
values = np.array(test)
values_2d = values.reshape(-1, 1)

# Setup Forest Algorithm
Forest = RandomForestClassifier()
Forest.fit(values_2d, years_int) # Train the Forest Algorithm

# Output and Accuracy Check
fpred = Forest.predict(values_2d) # Make Prediction based on dataset.

# By using fit module in Linear Regression, user can fit the data frequently and quickly
regr = linear_model.LinearRegression()
regr.fit(values_2d, years_int)
print("Coefficients: \n", regr.coef_)
print("Intercept: \n", regr.intercept_)
