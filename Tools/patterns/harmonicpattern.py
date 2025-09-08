import pandas as pd
import numpy as np
from scipy.signal import argrelextrema

def peak_detect(price):
    # Find our relative extrema
    # Return the max indexes of the extrema
    max_idx = list(argrelextrema(price, np.greater, order=10)[0])
    # Return the min indexes of the extrema
    min_idx = list(argrelextrema(price, np.less, order=10)[0])
    idx = max_idx + min_idx + [len(price) - 1]
    idx.sort()
    current_idx = idx[-5:]

    start = min(current_idx)
    end = max(current_idx)

    current_pat = price[current_idx]
    return current_idx, current_pat, start, end

def checkPattern(moves, err_allowed,AB_range,BC_range,CD_range):
    XA = moves[0]
    AB = moves[1]
    BC = moves[2]
    CD = moves[3]
    AB_range =  AB_range * abs(XA)
    BC_range = BC_range * abs(AB)
    CD_range = CD_range * abs(BC)   

    if XA>0 and AB<0 and BC>0 and CD<0:
        if AB_range[0] < abs(AB) < AB_range[1] and BC_range[0] < abs(BC) < BC_range[1] and CD_range[0] < abs(CD) < CD_range[1]:
           return 1
        else:
            return np.NaN
    elif XA<0 and AB>0 and BC<0 and CD>0:
        if AB_range[0] < abs(AB) < AB_range[1] and BC_range[0] < abs(BC) < BC_range[1] and CD_range[0] < abs(CD) < \
                CD_range[1]:
            return -1
        else:
            return np.NaN
    else:
        return np.NaN

def is_Gartley(moves, err_allowed):
    AB_range = np.array([0.618 - err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([0.382 - err_allowed, 0.886 + err_allowed]) 
    CD_range = np.array([1.27 - err_allowed, 1.618 + err_allowed])

    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)

def is_Butterfly(moves, err_allowed):
    AB_range = np.array([0.786 - err_allowed, 0.786 + err_allowed]) 
    BC_range = np.array([0.382 - err_allowed, 0.886 + err_allowed]) 
    CD_range = np.array([1.618 - err_allowed, 2.618 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)

def is_Bat(moves, err_allowed):
    AB_range = np.array([0.382 - err_allowed, 0.5 + err_allowed]) 
    BC_range = np.array([0.382 - err_allowed, 0.886 + err_allowed]) 
    CD_range = np.array([1.618 - err_allowed, 2.618 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)

def is_Crab(moves, err_allowed):
    AB_range = np.array([0.382 - err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([0.382 - err_allowed, 0.886 + err_allowed]) 
    CD_range = np.array([2.24 - err_allowed, 3.618 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)

def is_OnetowOne(moves, err_allowed):#One tow One
    AB_range = np.array([0.618 - err_allowed, 0.78 + err_allowed]) 
    BC_range = np.array([0.79 - err_allowed, 1.0 + err_allowed]) 
    CD_range = np.array([ 0.5- err_allowed, 0.618 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)

def is_DRIVESPATTERN(moves, err_allowed):#3 DRIVES PATTERN
    AB_range = np.array([0.618 - err_allowed, 0.78 + err_allowed]) 
    BC_range = np.array([1.27 - err_allowed, 1.618 + err_allowed]) 
    CD_range = np.array([0.618 - err_allowed,  0.78 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)

def is_MAXGARTLY(moves, err_allowed):#MAX GARTLY
    AB_range = np.array([ 0.38- err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([ 0.38- err_allowed, 0.88 + err_allowed]) 
    CD_range = np.array([ 1.13- err_allowed, 2.24 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ALTBAT(moves, err_allowed):#ALT BAT
    AB_range = np.array([ 0.38- err_allowed,0.39  + err_allowed]) 
    BC_range = np.array([0.38 - err_allowed, 0.88 + err_allowed]) 
    CD_range = np.array([ 2.0- err_allowed,3.618  + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_MAXBAT(moves, err_allowed):#MAX BAT
    AB_range = np.array([ 0.38- err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([ 0.38- err_allowed, 0.88 + err_allowed]) 
    CD_range = np.array([ 1.27- err_allowed, 2.618  + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_PERFECTCRAB(moves, err_allowed):#PERFECT CRAB
    AB_range = np.array([ 0.618- err_allowed, 0.619 + err_allowed]) 
    BC_range = np.array([ 0.38 - err_allowed, 0.88 + err_allowed]) 
    CD_range = np.array([ 0.314- err_allowed, 0.315 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ANTICYPHER(moves, err_allowed):#ANTI CYPHER
    AB_range = np.array([ 0.5- err_allowed, 0.78 + err_allowed]) 
    BC_range = np.array([ 0.707 - err_allowed, 0.886 + err_allowed]) 
    CD_range = np.array([ 1.618- err_allowed, 2.618 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ANTINEWCYPHER(moves, err_allowed):#ANTI NEW CYPHER
    AB_range = np.array([0.5 - err_allowed, 0.88 + err_allowed]) 
    BC_range = np.array([0.5 - err_allowed, 0.707 + err_allowed]) 
    CD_range = np.array([ 1.618- err_allowed,  2.618+ err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ANTINENSTAR(moves, err_allowed):#ANTI NEN-STAR
    AB_range = np.array([ 0.5- err_allowed, 0.782 + err_allowed]) 
    BC_range = np.array([ 0.707- err_allowed, 0.886+ err_allowed]) 
    CD_range = np.array([ 1.618- err_allowed, 2.618+ err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ANTISHARK(moves, err_allowed):#ANTI SHARK
    AB_range = np.array([ 0.38- err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([ 0.618- err_allowed, 0.886 + err_allowed]) 
    CD_range = np.array([ 1.618- err_allowed, 2.618 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ANTISHARK2(moves, err_allowed):#ANTI SHARK 2
    AB_range = np.array([ 0.38- err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([ 0.618 - err_allowed, 0.886 + err_allowed]) 
    CD_range = np.array([ 1.618- err_allowed, 2.618 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_SHARK(moves, err_allowed):#SHARK 
    AB_range = np.array([ 0.38- err_allowed, 0.88 + err_allowed]) 
    BC_range = np.array([ 1.13 - err_allowed, 1.618 + err_allowed]) 
    CD_range = np.array([ 1.618- err_allowed, 2.24 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_SIMPLECYPHER(moves, err_allowed):#SIMPLE CYPHER
    AB_range = np.array([ 0.38- err_allowed,0.618  + err_allowed]) 
    BC_range = np.array([ 1.13- err_allowed, 1.414 + err_allowed]) 
    CD_range = np.array([ 1.27- err_allowed, 2.0 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_NEWCYPHER(moves, err_allowed):#NEW CYPHER
    AB_range = np.array([0.38 - err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([1.414 - err_allowed, 2.14 + err_allowed]) 
    CD_range = np.array([ 1.27- err_allowed, 2.0  + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_NENSTAR(moves, err_allowed):#NEN STAR
    AB_range = np.array([0.38 - err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([ 1.13- err_allowed, 1.414 + err_allowed]) 
    CD_range = np.array([2.0 - err_allowed, 2.1 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_WHITESWAN(moves, err_allowed):#WHITE SWAN
    AB_range = np.array([ 0.38- err_allowed, 0.724 + err_allowed]) 
    BC_range = np.array([2.0- err_allowed, 4.2 + err_allowed]) 
    CD_range = np.array([ 0.5- err_allowed, 0.88 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_BLACKSWAN(moves, err_allowed):#BLACK SWAN
    AB_range = np.array([ 1.282- err_allowed, 2.618 + err_allowed]) 
    BC_range = np.array([ 0.23 - err_allowed, 0.5 + err_allowed]) 
    CD_range = np.array([ 1.13 - err_allowed, 2.0 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ANTIGARTLY(moves, err_allowed):#ANTI GARTLY
    AB_range = np.array([ 0.618- err_allowed, 0.782 + err_allowed]) 
    BC_range = np.array([ 1.13- err_allowed, 2.618 + err_allowed]) 
    CD_range = np.array([ 1.27- err_allowed, 1.28 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ANTIBAT(moves, err_allowed):#ANTI BAT
    AB_range = np.array([ 0.382- err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([ 1.13- err_allowed, 2.618  + err_allowed]) 
    CD_range = np.array([ 1.13- err_allowed, 1.14 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ANTIBUTTERFLY(moves, err_allowed):#ANTI BUTTERFLY
    AB_range = np.array([ 0.382- err_allowed, 0.618 + err_allowed]) 
    BC_range = np.array([ 1.13- err_allowed, 2.618 + err_allowed]) 
    CD_range = np.array([ 0.618- err_allowed, 0.78 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
def is_ANTICRAB(moves, err_allowed):#ANTI CRAB
    AB_range = np.array([ 0.23- err_allowed, 0.5 + err_allowed]) 
    BC_range = np.array([ 1.13- err_allowed, 2.618 + err_allowed]) 
    CD_range = np.array([ 1.618- err_allowed, 2.618 + err_allowed]) 
    return checkPattern(moves,err_allowed,AB_range,BC_range,CD_range)
