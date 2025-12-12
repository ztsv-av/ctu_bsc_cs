import numpy as np  
import pandas as pd

def main():     #computes and prints all nessecary values

    continueLoop = True   

    while continueLoop:     #continue loop until user doesn't want to insert new temperature values for the next day
        hourlyTemp = []
        hourlyTemp = getTemperatures(hourlyTemp)

        averageTemp = computeAverageTemp(hourlyTemp)

        maxTemp = computeMaxTemp(hourlyTemp)

        minTemp = computeMinTemp(hourlyTemp)

        displayTemperatures(hourlyTemp, averageTemp, maxTemp, minTemp)

        askUser = input('Do you want to process another days’ worth of temperatures? Please, input "yes" or "no": ')
        continueLoop = True if askUser == 'yes' else False


def getTemperatures(temperatures):      #creates a list with temperature values (gets from user) for 24 hours

    i = 0

    for i in range(24):     #this for loop asks user to insert temperature values 24 times (24 hours)
                            #and appends each value to the hourlyTemp list
        correctValue = False
        while not correctValue:     #if the value lies between -50 and +130 degrees, 
                                    #ask user to input correct value for the SAME hour.
                                    #If user inputs correct value, continue for loop.
            temp = input('Input temperature for ' + str(i) + ' hour: ')
            temp = int(temp)
            if temp < -50 or temp > 130:        #check if the value lies between -50 and +130
                print('Please, re-enter the value between -50 and +130 degrees')
            else:
                correctValue = True
        temperatures.append(float(temp))

    return temperatures


def computeAverageTemp(temperatures):   #computes average value of the temperature list

    return np.round(np.mean(temperatures), 3)

def computeMaxTemp(temperatures):   #finds maximum value in the temperature list

    return np.max(temperatures)


def computeMinTemp(temperatures):   #finds minimum value in the temperature list

    return np.min(temperatures)

def convertToHM(hours):     #converts 24 integers(hours) in a correct hour:minute format.
    
    correctHours = []
    for hour in hours:
        if hour < 10:       #E.g., if '1' is passed to the function, convert it to '01:00'
            correctHours.append('0' + str(hour) + ':00')
        else:       #E.g., if '21' is passed to the function, convert it to '21:00'
            correctHours.append(str(hour) + ':00')

    return correctHours


def displayTemperatures(hourlyTemp, averageTemp, maxTemp, minTemp):     #creates a dataframe with correct hour - temperature format

    hours = [i for i in range(24)]      #create a list that contains 24 integers, from 0 to 23
    hours = convertToHM(hours)      #call convertToHM() function

    hourlyData = pd.DataFrame(columns=['Hour', 'Temperature'])      #create an empty dataframe with 2 columns: 'Hour' and 'Temperature'
    hourlyData['Hour'] = hours      #'append' corrected 'hours' list to the dataframe under the 'Hour' column
    hourlyData['Temperature'] = hourlyTemp      #'append' 'hourlyTemp' list to the dataframe under the 'Temperature' column
    hourlyData.reset_index(drop=True)        #remove index column from the dataframe

    print(hourlyData)
    print('High Temperature: ' + str(maxTemp))
    print('Low Temperature: ' + str(minTemp))
    print('Average Temperature: ' + str(averageTemp))

main()