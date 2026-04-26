import random
import time

def getRandomDate(startDate, endDate):
    print("A randome date between", startDate, "and", endDate, "is:")
    randomGenerator=random.random()
    dataformat='%m/%d/%Y'

    startTime=time.mktime(time.strptime(startDate, dataformat))
    endTime=time.mktime(time.strptime(endDate, dataformat))
    randomTime=startTime + randomGenerator*(endTime-startTime)
    randomDate=time.strftime(dataformat, time.localtime(randomTime))
    return randomDate

print(getRandomDate("1/1/2020", "12/31/2020"))