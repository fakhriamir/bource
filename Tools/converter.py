import json
from datetime import datetime, timedelta

def gregorian_to_jalali(gy, gm, gd):
    g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    if(gy > 1600):
        jy = 979
        gy -= 1600
    else:
        jy = 0
        gy -= 621
    if(gm > 2):
        gy2 = gy+1
    else:
        gy2 = gy
    days = (365*gy) + (int((gy2+3)/4)) - (int((gy2+99)/100)) + \
        (int((gy2+399)/400)) - 80 + gd + g_d_m[gm-1]
    jy += 33*(int(days/12053))
    days %= 12053
    jy += 4*(int(days/1461))
    days %= 1461
    if(days > 365):
        jy += int((days-1)/365)
        days = (days-1) % 365
    if(days < 186):
        jm = 1+int(days/31)
        jd = 1+(days % 31)
    else:
        jm = 7+int((days-186)/30)
        jd = 1+((days-186) % 30)
    return [jy, jm, jd]


def jalali_to_gregorian(jy, jm, jd):
    if(jy > 979):
        gy = 1600
        jy -= 979
    else:
        gy = 621
    if(jm < 7):
        days = (jm-1)*31
    else:
        days = ((jm-7)*30)+186
    days += (365*jy) + ((int(jy/33))*8) + (int(((jy % 33)+3)/4)) + 78 + jd
    gy += 400*(int(days/146097))
    days %= 146097
    if(days > 36524):
        gy += 100*(int(--days/36524))
        days %= 36524
        if(days >= 365):
            days += 1
    gy += 4*(int(days/1461))
    days %= 1461
    if(days > 365):
        gy += int((days-1)/365)
        days = (days-1) % 365
    gd = days+1
    if((gy % 4 == 0 and gy % 100 != 0) or (gy % 400 == 0)):
        kab = 29
    else:
        kab = 28
    sal_a = [0, 31, kab, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    gm = 0
    while(gm < 13):
        v = sal_a[gm]
        if(gd <= v):
            break
        gd -= v
        gm += 1
    return [gy, gm, gd]


def date_str_to_int(date_str, seperator='/'):
    a = (str(date_str).strip()).split(seperator)
    return (int(a[0]) * 10000) + (int(a[1]) * 100) + int(a[2])


def date_int_to_date(s):
    timestamp = datetime.fromtimestamp(int(s))
    return timestamp.strftime('%Y-%m-%d %H:%M:%S')

def date_int_to_date_part(s):
    timestamp = datetime.fromtimestamp(int(s))
    return timestamp.strftime('%Y-%m-%d')
    
def date_date_to_int(s):
    s = datetime.strptime(str(s)+" 12:0:0", '%Y-%m-%d %H:%M:%S')
    #dt = datetime(s.year,s.month,s.day,0,0).timestamp()
    return int(s.timestamp())


def date_full_date_to_int(s):
    s = datetime.strptime(str(s), '%Y-%m-%d %H:%M:%S')
    #dt = datetime(s.year,s.month,s.day,0,0).timestamp()
    return int(s.timestamp())


def jalali_to_gregorian_int(jalali_int):
    #jalali_int = int(jalali_int.replace("/",""))
    d = jalali_int % 100
    m = int(jalali_int / 100) % 100
    y = int(jalali_int / 10000)
    if(y < 1000):
        y = y+1300
    # print(y)
    # print(m)
    # print(d)
    g = jalali_to_gregorian(y, m, d)
    res = (g[0] * 10000) + (g[1] * 100) + g[2]
    return res
# gregorian_to_jalali_int(date_str_to_int())
# gregorian_to_jalali_int(date_str_to_int(itemch.edate,"-"))


def gregorian_to_jalali_int(gregorian_int):
    d = gregorian_int % 100
    m = int(gregorian_int / 100) % 100
    y = int(gregorian_int / 10000)

    g = gregorian_to_jalali(y, m, d)
    res = (g[0] * 10000) + (g[1] * 100) + g[2]
    return res

def rowdict(row):
    d = {}
    for column in row.__table__.columns:
        d[column.name] = str(getattr(row, column.name))
    return d

def rowsdict(rows):
    b=[]
    for row in rows:
        d = {}
        for column in row.__table__.columns:
            d[column.name] = str(getattr(row, column.name))
        b.append(d)
    return json.dumps(b,ensure_ascii=False).encode('utf8')
"""
def gregorian_to_jalali(gy, gm, gd):
 g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
 if (gm > 2):
  gy2 = gy + 1
 else:
  gy2 = gy
 days = 355666 + (365 * gy) + ((gy2 + 3) // 4) - ((gy2 + 99) // 100) + ((gy2 + 399) // 400) + gd + g_d_m[gm - 1]
 jy = -1595 + (33 * (days // 12053))
 days %= 12053
 jy += 4 * (days // 1461)
 days %= 1461
 if (days > 365):
  jy += (days - 1) // 365
  days = (days - 1) % 365
 if (days < 186):
  jm = 1 + (days // 31)
  jd = 1 + (days % 31)
 else:
  jm = 7 + ((days - 186) // 30)
  jd = 1 + ((days - 186) % 30)
 return [jy, jm, jd]


def jalali_to_gregorian(jy, jm, jd):
 jy += 1595
 days = -355668 + (365 * jy) + ((jy // 33) * 8) + (((jy % 33) + 3) // 4) + jd
 if (jm < 7):
  days += (jm - 1) * 31
 else:
  days += ((jm - 7) * 30) + 186
 gy = 400 * (days // 146097)
 days %= 146097
 if (days > 36524):
  days -= 1
  gy += 100 * (days // 36524)
  days %= 36524
  if (days >= 365):
   days += 1
 gy += 4 * (days // 1461)
 days %= 1461
 if (days > 365):
  gy += ((days - 1) // 365)
  days = (days - 1) % 365
 gd = days + 1
 if ((gy % 4 == 0 and gy % 100 != 0) or (gy % 400 == 0)):
  kab = 29
 else:
  kab = 28
 sal_a = [0, 31, kab, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
 gm = 0
 while (gm < 13 and gd > sal_a[gm]):
  gd -= sal_a[gm]
  gm += 1
 return [gy, gm, gd]
"""
