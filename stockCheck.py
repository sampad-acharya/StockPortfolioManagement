# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 10:44:22 2020

@author: Sampad Acharya
"""

import requests
import csv
import matplotlib.pyplot as plt
import numpy as np

fileName="company_names.txt"
with open(fileName, 'r') as file:
    read_fileName=file.read()
    split_fileName=read_fileName.split("\n")
    
    for i in split_fileName:
        print(i + ":")
        stockCompany=i
        fileName=stockCompany+'.csv'
        timeSlots=["1605612341 1610796341"]
        #timeSlots=["1514160000 1518616000","1545609600 1550152000", "1577232000 1581688000" ]
        for j in timeSlots:
            timeRange= j.split(" ")
            
            url = 'https://query1.finance.yahoo.com/v7/finance/download/'+stockCompany+'?period1='+timeRange[0]+'&period2='+timeRange[1]+'&interval=1d&events=history&includeAdjustedClose=true'
            r = requests.get(url, allow_redirects=True)
            
            open(fileName, 'wb').write(r.content)
            
            
            with open(fileName, 'r') as file:
                reader = csv.reader(file)
                count=0
                closeVal=[]
                date=[]
                for row in reader:
                    if count !=0:
                       closeVal.append(float(row[4]))
                       date.append(row[0])
                    count=count+1
                    
            #closeVal=[float(np_float) for np_float in closeVal]
            
            closeVal = np.array(closeVal, dtype=np.float64)
            # red dashes, blue squares and green triangles
            #plt.plot(t, t, 'r--', t, t**2, 'bs', t, t**3, 'g^')
            #plt.ylabel(closeVal)
            #plt.xlabel(date)
            plt.plot(closeVal, linewidth=2.0)
            plt.show()        