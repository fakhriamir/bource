
'''

import matplotlib.pyplot as plt
import numpy as np
import tensorflow.compat.v1 as tf
tf.disable_v2_behavior()
#import tensorflow as tf'''
'''import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout, Bidirectional
from tensorflow.keras.callbacks import ModelCheckpoint, TensorBoard
from sklearn import preprocessing
from sklearn.model_selection import train_test_split
from yahoo_fin import stock_info as si
from collections import deque

import os
import pandas as pd
import random'''
#import fbprophet as Prophet
import tensorflow as tf

from sklearn.preprocessing import MinMaxScaler
from Model.pndata import *
import numpy as np
#from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import pandas_datareader as pdr
import pandas as pd
import matplotlib.pyplot as plt
import numpy,os
from os.path import exists
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import LSTM
import math
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error
from numpy import array
def myLSTM(BID):
    df = pdgetSwingPrice(BID)
    df = df.drop(['high','low','open'],1)
    df = df.drop(['date_time'], 1)
    #df = df[:500]
    
    sc=MinMaxScaler(feature_range=(0,1))
    df1=sc.fit_transform(np.array(df).reshape(-1,1))  
    training_size=int(len(df1)*0.65)
    test_size=len(df1)-training_size
    train_data,test_data=df1[0:training_size,:],df1[training_size:len(df1),:1]

    time_step =100
    X_train, y_train = create_dataset(train_data, time_step)
    X_test, y_test = create_dataset(test_data, time_step)
    print(X_train[0])


    path = ("%i.h5" %BID)

    if not exists(path):
    ## First layer
        model=Sequential()
        model.add(LSTM(units=50,input_shape=(X_train.shape[1],1),return_sequences=True))
        model.add(LSTM(units= 50,return_sequences=True))
        model.add(LSTM(units= 50,return_sequences=True))
        
        model.add(Dense(1))
        model.compile(optimizer='adam',loss='mean_squared_error')
        model.summary()
        model.fit(X_train,y_train,epochs=100,batch_size=64,validation_data=(X_test,y_test),verbose=1)
        model.save(path)
    else:
        model=tf.keras.models.load_model(path)    
    
    ### Lets Do the prediction and check performance metrics
    train_predict=model.predict(X_train)
    test_predict=model.predict(X_test)

    ##Transformback to original form
    train_predict=scaler.inverse_transform(train_predict)
    test_predict=scaler.inverse_transform(test_predict)

    
def create_dataset(dataset, time_step=3):
    dataX, dataY = [], []
    for i in range(len(dataset)-time_step-1):
        a = dataset[i:(i+time_step), 0]   
        dataX.append(a)
        dataY.append(dataset[i + time_step, 0])
    return np.array(dataX), np.array(dataY)

def fbprophet(BID):
    data = pdgetSwingPrice(BID)
    data = data.drop(['high','low','open'],1)
    data = data.drop(['date_time'], 1)

def getpredict():
    # Import data
    data = pdgetSwingPrice(28320293733348826)
    # Drop date variable
    # Dimensions of dataset
    data = data.drop(['high','low','open'],1)
    data = data.drop(['date_time'], 1)

    # Dimensions of dataset
    n = data.shape[0]
    p = data.shape[1]

    # Make data a np.array
    data = data.values

    # Training and test data
    train_start = 0
    train_end = int(np.floor(0.8*n))
    test_start = train_end + 1
    test_end = n
    data_train = data[np.arange(train_start, train_end), :]
    data_test = data[np.arange(test_start, test_end), :]

    # Scale data
    scaler = MinMaxScaler(feature_range=(-1, 1))
    scaler.fit(data_train)
    data_train = scaler.transform(data_train)
    data_test = scaler.transform(data_test)

    # Build X and y
    X_train = data_train[:, 1:]
    y_train = data_train[:, 0]
    X_test = data_test[:, 1:]
    y_test = data_test[:, 0]

    # Number of stocks in training data
    n_stocks = X_train.shape[1]

    # Neurons
    n_neurons_1 = 1024
    n_neurons_2 = 512
    n_neurons_3 = 256
    n_neurons_4 = 128

    # Session
    net = tf.InteractiveSession()

    # Placeholder
    X = tf.placeholder(dtype=tf.float32, shape=[None, n_stocks])
    Y = tf.placeholder(dtype=tf.float32, shape=[None])

    # Initializers
    sigma = 1
    weight_initializer = tf.variance_scaling_initializer(mode="fan_avg", distribution="uniform", scale=sigma)
    bias_initializer = tf.zeros_initializer()

    # Hidden weights
    W_hidden_1 = tf.Variable(weight_initializer([n_stocks, n_neurons_1]))
    bias_hidden_1 = tf.Variable(bias_initializer([n_neurons_1]))
    W_hidden_2 = tf.Variable(weight_initializer([n_neurons_1, n_neurons_2]))
    bias_hidden_2 = tf.Variable(bias_initializer([n_neurons_2]))
    W_hidden_3 = tf.Variable(weight_initializer([n_neurons_2, n_neurons_3]))
    bias_hidden_3 = tf.Variable(bias_initializer([n_neurons_3]))
    W_hidden_4 = tf.Variable(weight_initializer([n_neurons_3, n_neurons_4]))
    bias_hidden_4 = tf.Variable(bias_initializer([n_neurons_4]))

    # Output weights
    W_out = tf.Variable(weight_initializer([n_neurons_4, 1]))
    bias_out = tf.Variable(bias_initializer([1]))

    # Hidden layer
    hidden_1 = tf.nn.relu(tf.add(tf.matmul(X, W_hidden_1), bias_hidden_1))
    hidden_2 = tf.nn.relu(tf.add(tf.matmul(hidden_1, W_hidden_2), bias_hidden_2))
    hidden_3 = tf.nn.relu(tf.add(tf.matmul(hidden_2, W_hidden_3), bias_hidden_3))
    hidden_4 = tf.nn.relu(tf.add(tf.matmul(hidden_3, W_hidden_4), bias_hidden_4))

    # Output layer (transpose!)
    out = tf.transpose(tf.add(tf.matmul(hidden_4, W_out), bias_out))

    # Cost function
    mse = tf.reduce_mean(tf.squared_difference(out, Y))

    # Optimizer
    opt = tf.train.AdamOptimizer().minimize(mse)

    # Init
    net.run(tf.global_variables_initializer())

    # Setup plot
    plt.ion()
    fig = plt.figure()
    ax1 = fig.add_subplot(111)
    line1, = ax1.plot(y_test)
    line2, = ax1.plot(y_test * 0.5)
    plt.show()

    # Fit neural net
    batch_size = 256
    mse_train = []
    mse_test = []

    # Run
    epochs = 10
    for e in range(epochs):

        # Shuffle training data
        shuffle_indices = np.random.permutation(np.arange(len(y_train)))
        X_train = X_train[shuffle_indices]
        y_train = y_train[shuffle_indices]

        # Minibatch training
        for i in range(0, len(y_train) // batch_size):
            start = i * batch_size
            batch_x = X_train[start:start + batch_size]
            batch_y = y_train[start:start + batch_size]
            # Run optimizer with batch
            net.run(opt, feed_dict={X: batch_x, Y: batch_y})

            # Show progress
            if np.mod(i, 50) == 0:
                # MSE train and test
                mse_train.append(net.run(mse, feed_dict={X: X_train, Y: y_train}))
                mse_test.append(net.run(mse, feed_dict={X: X_test, Y: y_test}))
                print('MSE Train: ', mse_train[-1])
                print('MSE Test: ', mse_test[-1])
                # Prediction
                pred = net.run(out, feed_dict={X: X_test})
                line2.set_ydata(pred)
                plt.title('Epoch ' + str(e) + ', Batch ' + str(i))
                plt.pause(0.01)

def predict3day(BID):
    fdir = os.path.dirname(__file__).replace("Tools","")
    df = pdgetSwingPrice(BID)
    df = df.drop(['high','low','open'],1)
    df = df.drop(['date_time'], 1)

    df1=df.reset_index()['close']
    path = "%s/AI/Model/%i.h5" %(fdir,BID)
    if not exists(path):
        mylstm1(BID)
    
    scaler=MinMaxScaler(feature_range=(0,1))
    df1=scaler.fit_transform(np.array(df1).reshape(-1,1))

    model=Sequential() 
    model=tf.keras.models.load_model(path)    
  

    x_input=df1[len(df1)-101:].reshape(1,-1)
    temp_input=list(x_input)
    temp_input=temp_input[0].tolist()
    
    x_input=np.array(temp_input[1:])
    lst_output=[]
    n_steps=100
 
    for i in range(0,7):
        x_input=np.array(temp_input[i+1:])
        x_input=x_input.reshape(1,-1)
        x_input = x_input.reshape((1, n_steps, 1))
        # demonstrate prediction for next 10 days
        yhat = model.predict(x_input, verbose=0)
        print("{} day output {}".format(i,yhat))
        lst_output.extend(yhat.tolist())
        temp_input.extend(yhat[0].tolist())
    
    mypre = scaler.inverse_transform(lst_output)
    day_new=np.arange(1,101)
    day_pred=np.arange(101,131)

def mylstm1(BID):
    fdir = os.path.dirname(__file__).replace("Tools","")
    df = pdgetSwingPrice(BID)
    print(len(df))
    if(len(df)<200):
        return
    df = df.drop(['high','low','open'],1)
    df = df.drop(['date_time'], 1)

    df1=df.reset_index()['close']

    plt.plot(df1)


    scaler=MinMaxScaler(feature_range=(0,1))
    df1=scaler.fit_transform(np.array(df1).reshape(-1,1))

    ##splitting dataset into train and test split
    training_size=int(len(df1)*0.65)
    test_size=len(df1)-training_size
    train_data,test_data=df1[0:training_size,:],df1[training_size:len(df1),:1]


    time_step = 100
    X_train, y_train = create_dataset(train_data, time_step)
    X_test, ytest = create_dataset(test_data, time_step)


    # reshape input to be [samples, time steps, features] which is required for LSTM
    X_train =X_train.reshape(X_train.shape[0],X_train.shape[1] , 1)
    X_test = X_test.reshape(X_test.shape[0],X_test.shape[1] , 1)

    ### Create the Stacked LSTM model
    


    model=Sequential()

    path = "%s/AI/Model/%i.h5" %(fdir,BID)

    if not exists(path):
        model.add(LSTM(50,return_sequences=True,input_shape=(100,1)))
        model.add(LSTM(50,return_sequences=True))
        model.add(LSTM(50))
        model.add(Dense(1))
        model.compile(loss='mean_squared_error',optimizer='adam')

        model.fit(X_train,y_train,validation_data=(X_test,ytest),epochs=100,batch_size=64,verbose=1)
        model.save(path)
    else:
        model=tf.keras.models.load_model(path)    
  

    ### Lets Do the prediction and check performance metrics
    train_predict=model.predict(X_train)
    test_predict=model.predict(X_test)

    ##Transformback to original form
    train_predict=scaler.inverse_transform(train_predict)
    test_predict=scaler.inverse_transform(test_predict)


    ### Calculate RMSE performance metrics
    math.sqrt(mean_squared_error(y_train,train_predict))



    ### Test Data RMSE
    math.sqrt(mean_squared_error(ytest,test_predict))


    ### Plotting 
    # shift train predictions for plotting
    look_back=100
    trainPredictPlot = numpy.empty_like(df1)
    trainPredictPlot[:, :] = np.nan
    trainPredictPlot[look_back:len(train_predict)+look_back, :] = train_predict
    # shift test predictions for plotting
    testPredictPlot = numpy.empty_like(df1)
    testPredictPlot[:, :] = numpy.nan
    testPredictPlot[len(train_predict)+(look_back*2)+1:len(df1)-1, :] = test_predict
    # plot baseline and predictions
    plt.plot(scaler.inverse_transform(df1))
    plt.plot(trainPredictPlot)
    plt.plot(testPredictPlot)
    plt.savefig(f'{fdir}AI/img/{BID}.jpg')
    plt.clf()
    plt.cla()
    #plt.show()

    '''

    x_input=test_data[len(test_data)-101:].reshape(1,-1)
    #x_input.shape



    temp_input=list(x_input)
    temp_input=temp_input[0].tolist()
    
    x_input=np.array(temp_input[1:])
    lst_output=[]
    n_steps=100
    #i=0

    for i in range(0,30):
        x_input=np.array(temp_input[i+1:])
        x_input=x_input.reshape(1,-1)
        x_input = x_input.reshape((1, n_steps, 1))
        # demonstrate prediction for next 10 days
        yhat = model.predict(x_input, verbose=0)
        print("{} day output {}".format(i,yhat))
        lst_output.extend(yhat.tolist())
        temp_input.extend(yhat[0].tolist())

    day_new=np.arange(1,101)
    day_pred=np.arange(101,131)

    

    plt.plot(day_new,scaler.inverse_transform(df1[len(df)-100:]))
    plt.plot(day_pred,scaler.inverse_transform(lst_output))


    df3=df1.tolist()
    df3.extend(lst_output)
    plt.plot(df3[1200:])


    
    df3=scaler.inverse_transform(df3).tolist()
    plt.clf()
    plt.plot(df3)
    plt.show()
    print("")
    plt.clf()'''
    '''
  
    while(i<30):
        
        if(len(temp_input)>100):
            #print(temp_input)
            x_input=np.array(temp_input[1:])
            print("{} day input {}". format(i,x_input))
            x_input=x_input.reshape(1,-1)
            x_input = x_input[len(x_input)-100:]#.reshape((1, n_steps))
            x_input = x_input.reshape((1, n_steps, 1))
            #print(x_input)
            yhat = model.predict(x_input, verbose=0)
            print("{} day output {}".format(i,yhat))
            temp_input.extend(yhat[0].tolist())
            temp_input=temp_input[1:]
            #print(temp_input)
            lst_output.extend(yhat.tolist())
            i=i+1
        else:
            x_input = x_input.reshape((1, n_steps,1))
            yhat = model.predict(x_input, verbose=0)
            print(yhat[0])
            temp_input.extend(yhat[0].tolist())
            print(len(temp_input))
            lst_output.extend(yhat.tolist())
            i=i+1
        

    print(lst_output)


 '''
    





