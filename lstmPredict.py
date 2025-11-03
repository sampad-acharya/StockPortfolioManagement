# -*- coding: utf-8 -*-
"""
Created on Sun Jan 17 18:16:34 2021

@author: Sampad Acharya
"""


from keras.models import Sequential
from keras.layers import Dense
from keras.layers import LSTM
from keras.layers import Bidirectional
from scipy.ndimage import gaussian_filter1d
from scipy.signal import medfilt
from numpy.random import seed
seed(1)
from tensorflow import set_random_seed
set_random_seed(1)
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from numpy import array
from keras.models import model_from_json
# Make our plot a bit formal
font = {'family' : 'Arial',
        'weight' : 'normal',
        'size'   : 10}
plt.rc('font', **font)

#
# Set input number of timestamps and training days
#
n_timestamp = 50
#train_days = 1500  # number of days to train from
#testing_days = 500 # number of days to be predicted
n_epochs = 1000
filter_on = 1

#
# Select model type
# 1: Single cell
# 2: Stacked
# 3: Bidirectional
#
model_type = 2

url = "https://query1.finance.yahoo.com/v7/finance/download/AAPL?period1=474768000&period2=1610841600&interval=1d&events=history&includeAdjustedClose=true"
dataset = pd.read_csv(url)
#nnn=pd.read_csv(url)
numberOfInstances=dataset.shape[0]
train_days=int(numberOfInstances*0.75)
testing_days=numberOfInstances-train_days
if filter_on == 1:
    dataset['Close'] = medfilt(dataset['Close'], 3)
    dataset['Close'] = gaussian_filter1d(dataset['Close'], 1.2)

 
train_set = dataset[0:train_days].reset_index(drop=True)
test_set = dataset[train_days: train_days+testing_days].reset_index(drop=True)
training_set = train_set.iloc[:, 4:5].values
testing_set = test_set.iloc[:, 4:5].values


sc = MinMaxScaler(feature_range = (0, 1))
training_set_scaled = sc.fit_transform(training_set)
testing_set_scaled = sc.fit_transform(testing_set)

#X_train=training_set_scaled.reshape(training_set_scaled.shape[0],training_set_scaled.shape[1],1)
#
#X_test=testing_set_scaled.reshape(testing_set_scaled.shape[0],testing_set_scaled.shape[1],1)

def data_split(sequence, n_timestamp):
    X = []
    y = []
    for i in range(len(sequence)):
        end_ix = i + n_timestamp
        if end_ix > len(sequence)-1:
            break
        # i to end_ix as input
        # end_ix as target output
        seq_x, seq_y = sequence[i:end_ix], sequence[end_ix]
        X.append(seq_x)
        y.append(seq_y)
    return array(X), array(y)


X_train, y_train = data_split(training_set_scaled, n_timestamp)
X_train = X_train.reshape(X_train.shape[0], X_train.shape[1],1)
X_test, y_test = data_split(testing_set_scaled, n_timestamp)
X_test = X_test.reshape(X_test.shape[0], X_test.shape[1],1)

#

if model_type == 1:
    # Single cell LSTM
    model = Sequential()
    model.add(LSTM(units = 50, activation='relu',input_shape = (X_train.shape[1], 1)))
    model.add(Dense(units = 1))
if model_type == 2:
    # Stacked LSTM
    model = Sequential()
    model.add(LSTM(50, activation='relu', return_sequences=True, input_shape=(X_train.shape[1], 1)))
    model.add(LSTM(50, activation='relu'))
    model.add(Dense(1))
if model_type == 3:
    # Bidirectional LSTM
    model = Sequential()
    model.add(Bidirectional(LSTM(50, activation='relu'), input_shape=(X_train.shape[1], 1)))
    model.add(Dense(1))


#
# Start training
#
model.compile(optimizer = 'adam', loss = 'mean_squared_error')
history = model.fit(X_train, y_train, epochs = n_epochs, batch_size = 32)
loss = history.history['loss']
epochs = range(len(loss))

#
# Get predicted data
#
y_predicted = model.predict(X_test)

#
# 'De-normalize' the data
#
y_predicted_descaled = sc.inverse_transform(y_predicted)
y_train_descaled = sc.inverse_transform(y_train)
y_test_descaled = sc.inverse_transform(y_test)
y_pred = y_predicted.ravel()
y_pred = [round(yx, 2) for yx in y_pred]
y_tested = y_test.ravel()


mse = mean_squared_error(y_test_descaled, y_predicted_descaled)
r2 = r2_score(y_test_descaled, y_predicted_descaled)
print("mse=" + str(round(mse,2)))
print("r2=" + str(round(r2,2)))

model_json = model.to_json()
with open("model.json", "w") as json_file:
    json_file.write(model_json)
# serialize weights to HDF5
model.save_weights("model.h5")
print("Saved model to disk")


# load json and create model
#json_file = open('model.json', 'r')
#loaded_model_json = json_file.read()
#json_file.close()
#loaded_model = model_from_json(loaded_model_json)
## load weights into new model
#loaded_model.load_weights("model.h5")
#print("Loaded model from disk")
# 
## evaluate loaded model on test data
##loaded_model.compile(loss='binary_crossentropy', optimizer='rmsprop', metrics=['accuracy'])
#y_predicted = loaded_model.predict(X_test[:,:,:])
##print("%s: %.2f%%" % (loaded_model.metrics_names[1], score[1]*100))
#
#y_predicted_descaled = sc.inverse_transform(y_predicted)
#y_train_descaled = sc.inverse_transform(y_train)
#y_test_descaled = sc.inverse_transform(y_test)
#y_pred = y_predicted.ravel()
#y_pred = [round(yx, 2) for yx in y_pred]
#y_tested = y_test.ravel()
#
#
#mse = mean_squared_error(y_test_descaled, y_predicted_descaled)
#r2 = r2_score(y_test_descaled, y_predicted_descaled)
#print("mse=" + str(round(mse,2)))
#print("r2=" + str(round(r2,2)))