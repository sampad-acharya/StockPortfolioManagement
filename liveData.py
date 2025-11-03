# -*- coding: utf-8 -*-
"""
Created on Thu Jan 14 13:46:32 2021

@author: Sampad Acharya
#"""
 
from yahoo_fin import stock_info
from tabulate import tabulate
import time
from datetime import datetime
import requests
import csv
import matplotlib.pyplot as plt
import numpy as np
from pytz import timezone
import os



def live_price_list():
    global live_price
    loopCount=0
    live_price={}
    while(1):
        start_time = time.time()
        count=0
        tableList=[]
        for name in tokenList:
           table=[]
           try:
               liveStockPrice=stock_info.get_live_price(name)
               table.append(companyName[count])
               table.append(name)
               table.append(str(liveStockPrice))
               
               live_price[tokenList[count]]=str(liveStockPrice)
               if loopCount==0:
                   priceList,maxP,minP=info_over_time_range("365D",name)
                   price_list_dictionary[name]=priceList
               else:
                   priceList=price_list_dictionary[name]
               #current_price=float(live_price[name])
               yesterday_price=priceList[len(priceList)-2]
               if len(priceList)>22:
                  one_month_back_price=priceList[len(priceList)-22]
               else: 
                   one_month_back_price=priceList[0]
               one_year_back_price=priceList[0]
               current_price=float(str(liveStockPrice))
               
               change_in_price=(current_price-yesterday_price)*100/yesterday_price
               change_in_price_in_one_month=(current_price-one_month_back_price)*100/one_month_back_price
               change_in_price_in_one_year=(current_price-one_year_back_price)*100/one_year_back_price
               table.append(max(priceList))
               table.append(min(priceList))
               table.append(str(change_in_price))
               table.append(str(change_in_price_in_one_month))
               table.append(str(change_in_price_in_one_year))

               
               tableList.append(table)
               count=count+1
           except AssertionError:
               table.append(companyName[count])
               table.append(str("No Data Found"))
               table.append(str("No Data Found"))
               table.append(str("No Data Found"))
               table.append(str("No Data Found"))
               table.append(str("No Data Found"))
               table.append(str("No Data Found"))
               table.append(str("No Data Found"))
               tableList.append(table)
               #live_price[tokenList[count]]=str(liveStockPrice)
               count=count+1
    
        print("#######################################################################################################################")
        print(tabulate(tableList, headers=['Company Names','Ticket', 'Stock Price','Max Price','Min Price','1D Change','1M Change','1Y Change'], tablefmt='orgtbl'))
        print("#######################################################################################################################")
        print("#######################################################################################################################")
        #print("Total Runtime: %s seconds" % (float(time.time() - start_time)))    

        loopCount=loopCount+1
        if loop!=None:
            if loopCount==loop:
                break
        time.sleep(waitTime)
    
def get_ticket_list():
    
    global tokenList
    global companyName
    global tokenList
    tokenList=[]
    companyName=[]
    fileName="live_price_list.txt"
    with open(fileName, 'r') as file:
        read_fileName=file.read()
        split_fileName=read_fileName.split("\n")
        for name in split_fileName:
            token=name.split(" ")[1]
            if token != "":
               tokenList.append(token)
               companyName.append(name.split(" ")[0])
    
    
def timestamp_to_date(time_stamp):
    time_stamp=int(time_stamp)
    #time_stamp=time.time()
    date_now = str(datetime.fromtimestamp(time_stamp))
    return date_now
def date_to_timestamp(date_time):
    dateCheck=date_time.split(" ")[0].split("-")
    timeCheck=date_time.split(" ")[1].split(":")
    #now=datetime.now()
    now=datetime(int(dateCheck[0]),int(dateCheck[1]),int(dateCheck[2]),int(timeCheck[0]),int(timeCheck[1]),int(float(timeCheck[2])))
    timestamp = str(int(float(str(datetime.timestamp(now)))))
    return timestamp
    

def change_in_n_days(token,days):
    priceList,maxP,minP=info_over_time_range(days,token)
    current_price=float(live_price[token])
    yesterday_price=priceList[0]

    change_in_price=(current_price-yesterday_price)*100/yesterday_price
    return change_in_price,yesterday_price


def min_max_over_a_time_period(start_time,end_time,token):
    stockCompany=token
    fileName=stockCompany+'.csv'
    timeSlots=[start_time+" "+end_time]
    for j in timeSlots:
        timeRange= j.split(" ")
        url = 'https://query1.finance.yahoo.com/v7/finance/download/'+stockCompany+'?period1='+timeRange[0]+'&period2='+timeRange[1]+'&interval=1d&events=history&includeAdjustedClose=true'
        r = requests.get(url, allow_redirects=True)
        open(fileName, 'wb').write(r.content)
        with open(fileName, 'r') as file:
            reader = csv.reader(file)
            count=0
            closeVal=[]
            allHigh=[]
            allLow=[]
            date=[]
            for row in reader:
                if count !=0:
                   closeVal.append(float(row[4]))
                   allHigh.append(float(row[2]))
                   allLow.append(float(row[3]))
                   date.append(row[0])
                count=count+1
        if keep_the_files!=True:
            os.remove(fileName)
        #closeVal = np.array(closeVal, dtype=np.float64)
        maxPrice=max(allHigh)
        minPrice=min(allLow)
        return closeVal,maxPrice,minPrice

def info_over_time_range(timeRange,token):
    timeRange=timeRange.lower()
    if "y" in timeRange.lower():
        timeSpan=int(timeRange.split("y")[0])*365*86400
    elif "m" in timeRange.lower():
        timeSpan=int(timeRange.split("m")[0])*30*86400
    elif "d" in timeRange.lower():
        timeSpan=int(timeRange.split("d")[0])*86400
    else:
        print("Wrong Input")
        
    end_time=str(int(float(date_to_timestamp(str(datetime.now(timezone('US/Eastern'))).split("-05:00")[0]))))
    start_time=str(int(end_time)-timeSpan)
    closeValList=min_max_over_a_time_period(start_time,end_time,token)
    return closeValList
    


def plot_graph_for_any_given_range(start_date,end_date,token):
    
    start_date_time=start_date+" "+"05:00:00"
    end_date_time=end_date+" "+"17:00:00"
    start_timestamp=date_to_timestamp(start_date_time)
    end_timestamp=date_to_timestamp(end_date_time)
    closeVal,maxP,minP=min_max_over_a_time_period(start_timestamp,end_timestamp,token)
    closeVal = np.array(closeVal, dtype=np.float64)
#    startVal=closeVal[0]
#    endVal=closeVal[len(closeVal)-1]
    print("\nGraph for "+token+":")
    print("================")
    print("\nChange in Price in percentage: " +str((closeVal[len(closeVal)-1]-closeVal[0])*100/closeVal[0]))
    print("\nMaximum Price: "+str(maxP))
    print("\nMinimum Price: "+str(minP))

    
    plt.plot(closeVal, linewidth=2.0)
    plt.show()

def plot_multiple_graphs(start_time,end_time):
    
    fileName="company_names.txt"
    with open(fileName, 'r') as file:
        read_fileName=file.read()
        split_fileName=read_fileName.split("\n")
        
        for token in split_fileName:
            plot_graph_for_any_given_range(start_time,end_time,token)
            
def main():
    global start_time
    global waitTime
    global loop
    global valList
    global price_list_dictionary
    global keep_the_files
    global priceList
    start_time = time.time()
    keep_the_files=False
    waitTime=410
    loop=None
    #loop=1
    price_list_dictionary={}
    get_ticket_list()
    live_price_list()
#    Date=timestamp_to_date("1514160060") 
#    print(Date)    
#    stamp=date_to_timestamp("2017-12-24 16:01:00")
#    print(stamp)
#    print(datetime.now(timezone('US/Eastern')))
#    newStamp=date_to_timestamp(str(datetime.now(timezone('US/Eastern'))).split("-05:00")[0])
#    print(newStamp)
#    size = len(org_string)
#    mod_string = org_string[:size - 3]
#    valList,maxP,minP=info_over_time_range("1Y","AAPL")
#    print(maxP),lk
#    print(minP)
#    change=change_in_n_days("AAPL","200D")
#    print(change)
    #plot_multiple_graphs("2020-01-01","2020-12-31")
    
    
if __name__=="__main__":
   main()
