import csv
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import pandas_datareader as web
import datetime as dt
import arabic_reshaper
from bidi.algorithm import get_display
import tensorflow as tf
from Model.pndata import *
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense,Dropout,LSTM
from Model.other import Predict,addClass
from os.path import exists

left, width = .25, .5
bottom, height = .25, .5
right = left + width
top = bottom + height

def npredictBID(bid,fdir,edate):
  
    #load data
    company='FB'
    #start = dt.datetime(2012,1,1)
    #end=dt.datetime.now()
    data = pdgetSwingPriceHLC(bid,edate) #web.DataReader(company,'yahoo',start,end)
    if data.shape[0]<140:
        return
    #print(data)
    #data.to_csv('out.csv')
    #csv.writer(data, delimiter=',')
    
    #prepare data
    scaler= MinMaxScaler(feature_range=(0,1))
    scaled_data=scaler.fit_transform(data["close"].values.reshape(-1,1))

    prediction_days=60

    x_train=[]
    y_train=[]

    for x in range(prediction_days,len(scaled_data)):
        x_train.append(scaled_data[x-prediction_days:x,0])
        y_train.append(scaled_data[x,0])

    x_train,y_train=np.array(x_train),np.array(y_train)
    x_train = np.reshape(x_train,(x_train.shape[0],x_train.shape[1],1))

    #build model
    tf.keras.backend.clear_session()
    model = Sequential()
    path = Path("%i.h5" %bid)

    if not exists(path):
        model.add(LSTM(units=50,return_sequences=True,input_shape=(x_train.shape[1],1)))
        model.add(Dropout(0.2))
        model.add(LSTM(units=50,return_sequences=True))
        model.add(Dropout(0.2))
        model.add(LSTM(units=50))
        model.add(Dropout(0.2))
        model.add(Dense(units=1)) #predict of the next close

        model.compile(optimizer='adam',loss='mean_squared_error')
        model.fit(x_train,y_train,epochs=10,batch_size=32,)
        model.save(path)
    else:
        model=tf.keras.models.load_model(path)
    #test the model 
    #load test data
    test_start=dt.datetime(2020,1,1)
    test_end=dt.datetime.now()
    test_data =data # pdgetSwingPriceHLC(28320293733348826)#web.DataReader(company,'yahoo',test_start,test_end)
    actual_prices=test_data['close'].values

    total_dataset = pd.concat((data['close'],test_data['close']),axis=0)

    model_inputs=total_dataset[len(total_dataset)-len(test_data)-prediction_days:].values
    model_inputs = model_inputs.reshape(-1,1)
    model_inputs=scaler.transform(model_inputs)

    #make prediction
    x_test=[]
    for x in range(prediction_days,len(model_inputs)):
        x_test.append(model_inputs[x-prediction_days:x,0])

    x_test = np.array(x_test)
    x_test=np.reshape(x_test,(x_test.shape[0],x_test.shape[1],1))
    predicted_prices=model.predict(x_test)
    predicted_prices=scaler.inverse_transform(predicted_prices)


    #plot the test prediction
    fee=get_display(arabic_reshaper.reshape("قیمت"))
    pre=get_display(arabic_reshaper.reshape("پیش بینی"))

    time=get_display(arabic_reshaper.reshape("زمان"))

    plt.plot(actual_prices,color="black",label=fee)
    plt.plot(predicted_prices,color="green",label=pre)
    #plt.title(f"{company} comp" )
    plt.xlabel(time)
    plt.ylabel(fee)
    plt.legend()
    folDate = str(edate).replace('/','')

    #fig = plt.figure()
    #ax = fig.add_axes([0, 0, 1, 1])
    #ax.text(0.5*(left+right), 0.5*(bottom+top), 'NBX.ir',       horizontalalignment='center',        verticalalignment='center',        fontsize=20, color='red',        transform=ax.transAxes)

    plt.savefig(f'{fdir}/static/img/graph/{folDate}-{bid}.jpg')
    #plt.show()
    plt.close()
  
    #predict next day

    real_data = [model_inputs[len(model_inputs)+1-prediction_days:len(model_inputs+1),0]]
    real_data = np.array(real_data)
    real_data=np.reshape(real_data,(real_data.shape[0],real_data.shape[1],1))

    prediction = model.predict(real_data)
    prediction = scaler.inverse_transform(prediction)
    pr = Predict(bid=bid,edate=dt.datetime.strptime(str(edate)+" 12:0:0", '%m/%d/%Y %H:%M:%S').date(),price=int(prediction[0][0]))
    addClass(pr)
    print(f"predic:{prediction}")
    #model.dis.clear_session()
   