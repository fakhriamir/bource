import matplotlib.pyplot as plt
import datetime
from Tools.patterns.harmonicpattern import *
from Model.other import *
from Model.pndata import *
from Model.price import *
def harmonicAnalyze(bid):
    #result,cnt = getPriceCandle(bid)
    #print("row count %i" %cnt)
    #if(cnt<=3):
    #    return
    # Importing Data
    #data = pd.read_csv('file.csv')
    data = pd_getPrice(bid)
    #for item in result:
    #    dt = datetime.strptime("%s 12:00:00.00" %item.time,'%Y-%m-%d %H:%M:%S.%f')
    #    data = data.append({'time': dt,'Open': item.open,'High': item.high,'Low': item.low,'Close': item.close,'Volume': item.volume}, ignore_index=True)
 

    data['time'] = pd.to_datetime(data['time'], format='%Y-%m-%d %H:%M:%S.%f')
    data = data.set_index(data['time'])
    data = data.drop_duplicates(keep=False)
    price = data['close'].copy()
    #print(price)
    err_allowed = 10.0/100

    # Find peaks
    for i in range(200, len(price)):
        #print(i)
        current_idx, current_pat, start, end = peak_detect(price.values[:i])
        #print(current_pat)
        if(len(current_pat)<5):
            continue
        #print(len(current_pat))
        XA = current_pat[1] - current_pat[0]
        AB = current_pat[2] - current_pat[1]
        BC = current_pat[3] - current_pat[2]
        CD = current_pat[4] - current_pat[3]

        moves = [XA, AB, BC, CD]

        gartley = is_Gartley(moves, err_allowed)
        butterfly = is_Butterfly(moves, err_allowed)
        bat = is_Bat(moves, err_allowed)
        crab = is_Crab(moves, err_allowed)
        OnetowOne=is_OnetowOne(moves, err_allowed)
        DRIVESPATTERN=is_DRIVESPATTERN(moves, err_allowed)
        MAXGARTLY=is_MAXGARTLY(moves, err_allowed)
        ALTBAT=is_ALTBAT(moves, err_allowed)
        MAXBAT=is_MAXBAT(moves, err_allowed)
        PERFECTCRAB=is_PERFECTCRAB(moves, err_allowed)
        ANTICYPHER=is_ANTICYPHER(moves, err_allowed)
        ANTINEWCYPHER=is_ANTINEWCYPHER(moves, err_allowed)
        ANTINENSTAR=is_ANTINENSTAR(moves, err_allowed)
        ANTISHARK=is_ANTISHARK(moves, err_allowed)
        ANTISHARK2=is_ANTISHARK2(moves, err_allowed)
        SHARK=is_SHARK(moves, err_allowed)
        SIMPLECYPHER=is_SIMPLECYPHER(moves, err_allowed)
        NEWCYPHER=is_NEWCYPHER(moves, err_allowed)
        NENSTAR=is_NENSTAR(moves, err_allowed)
        WHITESWAN=is_WHITESWAN(moves, err_allowed)
        BLACKSWAN=is_BLACKSWAN(moves, err_allowed)
        ANTIGARTLY=is_ANTIGARTLY(moves, err_allowed)
        ANTIBAT=is_ANTIBAT(moves, err_allowed)
        ANTIBUTTERFLY=is_ANTIBUTTERFLY(moves, err_allowed)
        ANTICRAB=is_ANTICRAB(moves, err_allowed)
           
        harmonics = np.array([gartley, butterfly, bat, crab, OnetowOne , DRIVESPATTERN , MAXGARTLY , ALTBAT , MAXBAT , PERFECTCRAB , ANTICYPHER , ANTINEWCYPHER , ANTINENSTAR , ANTISHARK , ANTISHARK2 , SHARK , SIMPLECYPHER , NEWCYPHER , NENSTAR , WHITESWAN , BLACKSWAN , ANTIGARTLY , ANTIBAT , ANTIBUTTERFLY , ANTICRAB ])
      
        labels = [
            'Gartley',
            'Butterfly',
            'Bat',
            'Crab','One tow One','DRIVESPATTERN','MAXGARTLY','ALTBAT','MAXBAT','PERFECTCRAB','ANTICYPHER','ANTINEWCYPHER','ANTINENSTAR','ANTISHARK','ANTISHARK2','SHARK','SIMPLECYPHER','NEWCYPHER','NENSTAR','WHITESWAN','BLACKSWAN','ANTIGARTLY','ANTIBAT','ANTIBUTTERFLY','ANTICRAB'
        ]
        
        if np.any(harmonics == 1) or np.any(harmonics == -1):
            for j in range(0, len(harmonics)):
                if harmonics[j] == 1 or harmonics[j] == -1:
                    #sense = 'Bearish ' if harmonics[j] == -1 else 'Bullish '

                    #print(labels[j])
                    #print(current_idx[0])
                    #print(data.iat[current_idx[0], 0].strftime("%Y-%m-%d")) 
                    #print(data.iat[current_idx[1], 0].strftime("%Y-%m-%d")) 
                    #print(data.iat[current_idx[2], 0].strftime("%Y-%m-%d")) 
                    #print(data.iat[current_idx[3], 0].strftime("%Y-%m-%d")) 
                    #print(data.iat[current_idx[4], 0].strftime("%Y-%m-%d")) 
                    an = Analyze(bid=bid,type=((j+50)*harmonics[j]),edate=data.iat[current_idx[4], 0].strftime("%m/%d/%Y"),val= data.iat[current_idx[0], 0].strftime("%m/%d/%Y"),
                        val1=data.iat[current_idx[1], 0].strftime("%m/%d/%Y"),
                        val2=data.iat[current_idx[2], 0].strftime("%m/%d/%Y"),
                        val3=data.iat[current_idx[3], 0].strftime("%m/%d/%Y"),
                        val4=data.iat[current_idx[4], 0].strftime("%m/%d/%Y")
                    )
                    addAnalyze(an)
                    #print(data._get_value(current_idx[1], 'time') )
                    #print(data._get_value(current_idx[2], 'time') )
                    #print(data._get_value(current_idx[3], 'time') )
                    #print(data._get_value(current_idx[4], 'time') )
                    #label = sense + labels[j] + ' Found'


                    #plt.title(label)
                    #plt.plot(np.arange(start, i+15), price.values[start:i+15])
                    #plt.scatter(current_idx, current_pat, c='r')
                    #plt.show()