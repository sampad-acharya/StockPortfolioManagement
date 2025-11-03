# -*- coding: utf-8 -*-
"""
Created on Sat Jan  2 20:45:30 2021

@author: Sampad Acharya
"""

numberOfParticularStocks={}
expectedEquityVal=[]
totalInvestment=[]
investedAveragePrice={}
total=[]
newTotal=[]
stockNames=[]
fileName="equity_list.txt"
with open(fileName, 'r') as file:
    read_fileName= read_fileName=file.read()
    read_fileName=read_fileName.replace(",","")
    split_fileName=read_fileName.split("\n")
    idxVal=2
    numberOfDifferentStocks= int(len(split_fileName)/7)
    for i in range(numberOfDifferentStocks):
        #print(split_fileName[(i*7)+idxVal-1])
        if float(split_fileName[(i*7)+3].split("$")[1])>=float(split_fileName[(i*7)+4].split("$")[1]):
            signMultiplier=1
        else:
            signMultiplier=-1
        stockNames.append(split_fileName[(i*7)+1])
        numberOfParticularStocks[split_fileName[(i*7)+1]]=split_fileName[(i*7)+2]
        investedAveragePrice[split_fileName[(i*7)+1]]=split_fileName[(i*7)+4]
        total.append(float(split_fileName[(i*7)+2])*float(split_fileName[(i*7)+4].split("$")[1]))
        #print((float(split_fileName[(i*7)+2])*float(split_fileName[(i*7)+4].split("$")[1]))+(signMultiplier*float(split_fileName[(i*7)+5].replace("$",""))))
        newTotal.append((float(split_fileName[(i*7)+2])*float(split_fileName[(i*7)+4].split("$")[1]))+(signMultiplier*float(split_fileName[(i*7)+5].replace("$",""))))
        #print(signMultiplier*float(split_fileName[(i*7)+5].replace("$","")))
fileName="expected_price.txt"
with open(fileName, 'r') as file:
    read_fileName=file.read()
    split_fileName=read_fileName.split("\n")
#    for i in stockNames:
#        if i not in read_fileName:
#            price=input("What is the expected price for" +i )
    for i in split_fileName:
        info=i.split(" ")
        expectedEquityVal.append(float(numberOfParticularStocks[info[0]])*float(info[1]))
        averapePrice=info[1].split("$")[0]
        averapePrice=investedAveragePrice[info[0]]
        averapePrice=averapePrice.split("$")[1]
        #print(averapePrice)
        totalInvestment.append(float(numberOfParticularStocks[info[0]])*float(averapePrice))
#print(sum(total))
    
total_expected_equity=sum(expectedEquityVal)
totalInvestmentInMarket=sum(totalInvestment)
total=sum(total)
initialInvestment=45650
print("\nTotal expected equity is: " + str(total_expected_equity))
print("\nTotal investment in market is: " + str(initialInvestment))

print("\nProfit after investment: " + str(total_expected_equity-initialInvestment))
print("\nPercentage of profit: "+ str(((total_expected_equity-initialInvestment)*100)/initialInvestment))

#print("\nTotal investment in market is: " + str(total))
#print("\nProfit after investment: " + str(total_expected_equity-total))
#print("\nPercentage of profit: "+ str(((total_expected_equity-total)*100)/total))
    
