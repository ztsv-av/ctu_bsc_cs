import json
import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import tensorflow as tf

from sklearn.model_selection import train_test_split


def getJsonFile(url):
    """
    makes a request to a web page and
    sends a GET request to the specified url
    to parse json data.

    parameters
    ----------
        url : string
            link to where to load a JSON file from

    returns
    -------
        data : array
            loaded json data converted to list
    """

    request = requests.get(url)
    text = request.text

    data = json.loads(text)

    return data


def datasetJson(url, column_to_examine, corr_threshold):
    """
    use to capture, process and analyze PLACES: County Data (GIS Friendly Format) data 
    based on the provided url to a JSON file.

    parameters
    ----------
        url : string
            link to the JSON file
        
        column_to_examine : string
            name of the feature which needs to be predicted
        
        corr_threshold : float
            correlation threshold
            used to sort out features where correlation with the
            'column_to_examine' feature is lower that this threshold

    returns
    -------
        x : array
            array of independent, training features
        y : array
            array of target features
    """

    # load data from url
    places_json = getJsonFile(url)

    # use only data from 'data' key
    places_data = places_json['data']

    # remove unnecessary features
    data = [row[12:-3] for row in places_data]

    # remove confidence intervals (every odd index, except for 1)
    # and remove rows where row contains NaN values
    nones = []
    removed_idxs = 0
    for idx, row in enumerate(data):
        del row[2::2]
        if None in row:
            nones.append(idx + removed_idxs)
            removed_idxs -= 1
    for idx in nones:
        data.pop(idx)

    # remove crude rates
    for idx, row in enumerate(data):
        del row[1::2]

    # descriptions for corresponding data
    desc_data = places_json['meta']['view']['columns']

    descs = []
    for desc in desc_data:
        if 'description' in desc:
            descs.append(desc['description'])

    descs = descs[4:-4]

    clear_descs = []
    for desc in descs:
        if not (('Model-based estimate for crude prevalence' in desc) or ('Estimated confidence interval' in desc)):
            clear_descs.append(desc)

    # create proper column names for correlation matrix
    column_names = [[] for value in range(len(clear_descs))]
    column_names[0] = 'population'
    for desc_idx, desc in enumerate(clear_descs[1:]):
        desc_s = desc.split(' ')
        first = 0
        last = -1
        for word_idx, word in enumerate(desc_s):
            if (word == 'of') and (first == 0):
                first = word_idx
            if (word == 'among') and (last == -1):
                last = word_idx
        column_name = ' '.join(desc_s[first+1:last])
        column_names[desc_idx + 1] = column_name
    
    # create dataframe for correlation matrix
    # and convert values to float
    data_pd = pd.DataFrame(data=data, columns=column_names)
    data_pd = data_pd.astype(float)

    # create correlation matrix
    # and only use data for training based on the correlations
    # with specified column_to_examine column
    # and correlation threshold
    correlation_matrix = data_pd.corr()
    correlations = correlation_matrix[column_to_examine].sort_values(ascending=False)

    names_to_feed = []
    for name, value in correlations.iteritems():
        if value > corr_threshold:
            names_to_feed.append(name)
    
    data_to_feed = data_pd[names_to_feed].values

    # prepare data for training
    x = [row[1:] for row in data_to_feed]
    y = [row[0] for row in data_to_feed]

    return x, y


def createModel(normalizer):
    """
    creates a simple deep neural network regression model
    consisting of a normalization layer, fully connected dense layer, 
    dropout layer for regularization, another fully connected dense layer,
    and finally 1 neuron dense prediction layer.

    parameters
    ----------
        normalizer : tf.keras.layers.Normalization object
            normalization layer adapted on x_train data

    returns
    -------
        model : object
            DNN regression model
    """


    model = tf.keras.Sequential([
        normalizer,
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dense(1)
    ])
    
    return model

# initialize training and testing datasets
x, y = datasetJson(
    'https://chronicdata.cdc.gov/views/i46a-9kgh/rows.json?accessType=DOWNLOAD', 
    'mental health not good for >=14 days', 
    0.5)

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, shuffle=True, random_state=1337)
x_train, x_test, y_train, y_test = np.array(x_train), np.array(x_test), np.array(y_train), np.array(y_test)


# initialize normalization layer and a model
normalizer = tf.keras.layers.Normalization(axis=-1)
normalizer.adapt(np.array(x_train))

model = createModel(normalizer)

# complie a model
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001), 
    loss='mse', 
    metrics=[tf.keras.metrics.RootMeanSquaredError()])

# define necessary callbacks
reduce_lr_callback = tf.keras.callbacks.ReduceLROnPlateau(
    monitor='loss', factor=0.5, patience=3, min_lr=0.00001)
early_stop_callback = tf.keras.callbacks.EarlyStopping(monitor='loss', patience=5)

# start fit
model.fit(
    x_train, y_train,
    batch_size=64, epochs=100,
    callbacks=[reduce_lr_callback, early_stop_callback],
    verbose=0)

# check model perfomance
test_evaluation = model.evaluate(x_test, y_test, verbose=0)
test_predictions = model.predict(x_test).flatten()

a = plt.axes(aspect='equal')
plt.scatter(y_test, test_predictions, c='red')
plt.xlabel('True Values')
plt.ylabel('Predictions')
lims = [5, 30]
plt.xlim(lims)
plt.ylim(lims)
_ = plt.plot(lims, lims)
