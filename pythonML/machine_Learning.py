import numpy

from scipy import stats
import matplotlib.pyplot as pit

from sklearn.metrics import r2_score
from sklearn import linear_model

import pandas as pd
from sklearn.preprocessing import StandardScaler

numpy.random.seed(2)


'''
 MAcHINE LEARNING
 
 1. Meam, Media and Mode
 2. Standerd deviation
 3. Percentile
 4. Data Distribution
 5. Normal Data Distribution
 6. Scatter Plot
 7. Linear Regression
 6. Polynomial Regression
 7. Multiple Regression
 8. Scale                  Scale(new value) = (orignal value - mean)/standerd devation
 9. Train/Test
 10. Decision Tree
 11. Confusion Matrix
 12. Hierarchical Cluustering
 13. Logic Regression
 14. Grid search
 15. Catagorical Data
 16. K-means
 17. Bootstrap Aggregation
 18. Cross Validation
 19. AUC- ROC Curve
 20. K-nearest neighbore
 

 https://numpy.org/
 https://scipy.org/
 https://matplotlib.org/
 https://pandas.pydata.org/
 https://scikit-learn.org/stable/
'''

class MachineLearning:    
    def __init__(self, name):
        self.name = name
    
    def printName(self):
       	print("my name is : " + self.name)
	 	   
    
    # Machine Learning: Mean, Median and Mode (MMM) 
    def meanModeMedian(self):
       	speed = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 88]
       	ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]
        x = numpy.mean(speed)             # mean
       	y = numpy.median(speed)           # media
       	z = stats.mode(speed)             # mode   
      
       	print(f'Mean speed of car is : {x} ')
       	print(f'Median speed of car is : {y} ')
       	print(f'Mode speed of car is : {z} ')  
        
        sd = numpy.std(speed)             # standerd deviavtion
        var = numpy.var(speed)            # variabce
        per = numpy.percentile(ages, 75)  # Percentile
        
        print(f'Standerd devation of speed is : {sd}' )
        print(f'Variable of car soeed is : {var} ' )
        print(f'75 percentile of age list is :{per} ')
     
    def DataDistribution(self):
        data_distribution = numpy.random.uniform(0.0, 5.0, 250)
        print(data_distribution)

    def hist_Uniform(self):
        data_distribution = numpy.random.uniform(0.0, 5.0, 250)
        pit.hist(data_distribution, 5)
        pit.show()

    def hist_Normal(self):
        normal_data_distribution = numpy.random.normal(5.0, 1.0, 100000)
        print(normal_data_distribution)
        pit.hist(normal_data_distribution, 100)
        pit.show()
        
    def histBigData(self):
        big_data_distribution = numpy.random.uniform(0.0, 5.0, 100000)
        pit.hist(big_data_distribution, 100)
        pit.show()

   
    def randomDataDistribution(self):
       random_data_distribution_x = numpy.random.normal(5.0, 1.0, 1000)
       random_data_distribution_y = numpy.random.normal(10.0, 2.0, 1000)  
       pit.scatter(random_data_distribution_x, random_data_distribution_y)
       pit.show()

    def ScatterPlot(self):
       x_axis = [5,7,8,7,2,17,2,9,4,11,12,9,6]
       y_axis = [99,86,87,88,111,86,103,87,94,78,77,85,86]
       pit.scatter(x_axis, y_axis)
       pit.show()

    def linearRegression(self):
        x_axis = [5,7,8,7,2,17,2,9,4,11,12,9,6]
        y_axis = [99,86,87,88,111,86,103,87,94,78,77,85,86]
        slope, intercept, r, p, std_err = stats.linregress(x_axis, y_axis)
        def myfunc(x_axis):
	        return slope * x_axis + intercept

        mymodel = list(map(myfunc, x_axis))
        print("Relationship of x and y is : %5.3f. " %  r)
        speed_at_10 = myfunc(10)

        print('Let us predict the speed of 10 years old car. speed at 10 is %5.3f.  ' % speed_at_10)
        pit.scatter(x_axis, y_axis)
        pit.plot(x_axis, mymodel)
        pit.show()
     
    def lr_badFit(self):
        x_1 = [89,43,36,36,95,10,66,34,38,20,26,29,48,64,6,5,36,66,72,40]
        y_1 = [21,46,3,35,67,95,53,72,58,10,26,34,90,33,38,20,56,2,47,15]
        slope, intercept, r, p, std_err = stats.linregress(x_1, y_1)
        def myfun(x_1):
            return slope * x_1 + intercept
        mymodel = list(map(myfun, x_1))
        print("Relationship of x and y is : %5.3f. " %  r)
        pit.scatter(x_1, y_1)
        pit.plot(x_1, mymodel)
        pit.show()
     
    def polynomialRegression(self):

        x = [1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
        y = [100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]
        mymodel = numpy.poly1d(numpy.polyfit(x,y,3))
        myline = numpy.linspace(1, 22, 100)
        r_squared = r2_score(y, mymodel(x))
        speed = mymodel(17)
        print(f'The releationship b/n x and y is measured using r-square value [0 no relation and 1 meand 100 related]:  {r_squared}')
        print(f'Pridict the speed of cat that pass toolbooth around the time 17:00 : {speed}')
        pit.scatter(x, y)
        pit.plot(myline, mymodel(myline))
        pit.show()
    def pr_badfit(self):
        x = [89,43,36,36,95,10,66,34,38,20,26,29,48,64,6,5,36,66,72,40]
        y = [21,46,3,35,67,95,53,72,58,10,26,34,90,33,38,20,56,2,47,15]

        mymodel = numpy.poly1d(numpy.polyfit(x, y, 3))
        myline = numpy.linspace(2, 95, 100)
        r_squared = r2_score(y, mymodel(x))
        print(f'The releationship b/n x and y is measured using r-square value [0 no relation and 1 meand 100 related]:  {r_squared}')
        pit.scatter(x, y)
        pit.plot(myline, mymodel(myline))
        pit.show()

class MachineLearningMR:
    def __init__(self, name) -> None:
        self.name=name
    def printName(self):
        print("\nName of the program is : " + self.name)
        print("Pandas version is : " + pd.__version__)
        print(f'Maximum row of system is : {pd.options.display.max_rows} \n')
        pd.options.display.max_rows = 999
        print(f'Maximum row of system is : {pd.options.display.max_rows} \n')
        
    def multipleRegression(self):
        df = pd.read_csv('data.csv')
        
        X = df[['Weight', 'Volume']]
        y = df['CO2']
        regr = linear_model.LinearRegression()
        regr.fit(X, y)
        
        predictedCO2 = regr.predict([[2300, 1300]])
        print(f'Predict the CO2 emission of a car where weight is 2300kg, and the volume is 1300cm is : {predictedCO2}')
        print(f'Coefficient is : {regr.coef_}')
        Weight, Volume = regr.coef_
        print(f'Weight = {Weight} \nVolume = {Volume}')
        #print(df.to_string())
    def scale(self):
        df = pd.read_csv('data_scale.csv')
        X = df[['Weight', 'Volume']]
        y = df['CO2']
        scaleValue = StandardScaler()
        scaledX = scaleValue.fit_transform(X)
        print(scaledX)
        regr = linear_model.LinearRegression()
        regr.fit(scaledX, y)
        
        scaled = scaleValue.transform([[2300, 1.3]])
        predictedCO2 = regr.predict([scaled[0]])
        
        print(f'predict the CO2 emission from 1.3 liter car that weight 2300 kg is : {predictedCO2}')
        
    def train_test(self):
        
	    # data set illustrate 100 customers in shop and their shopping habits
	    # x axis represents the number of minute before makeing a purchase
	    # y asix represents the amount of money spent on purchase
	    x = numpy.random.normal(3, 1, 100)
	    y = numpy.random.normal(150, 40, 100) /x

	    train_x = x[:80]
	    train_y = y[:80]

	    test_x = x[80:]
	    test_y = y[80:]

	    mymodel_train = numpy.poly1d(numpy.polyfit(train_x, train_y, 4))
	    mymodel_test = numpy.poly1d(numpy.polyfit(test_x, test_y, 4))
	    myline = numpy.linspace(0, 6, 100)

	    r2_train = r2_score(train_y, mymodel_train(train_x))
	    r2_test = r2_score(test_y, mymodel_test(test_x))

	    print(f'The relationship between the minutes a customer stay in shop and how much money they spend is {r2_train}')
	    print(f'The relationship between the minutes a customer stay in shop and how much money they spend is {r2_test}')


	    # pridict values

	    print(mymodel_train(5))
	    print(mymodel_test(5))

	    pit.scatter(train_x, train_y)
	    pit.plot(myline, mymodel_train(myline))
	    pit.show()

	    pit.scatter(test_x, test_y)
	    pit.plot(myline, mymodel_test(myline))
	    pit.show()





#p = MachineLearning("Brook")
#p.printName()        
def main_1():    
   ml = MachineLearning("Linear and polynomial regression")
   ml.printName()
   ml.hist_Normal()
   '''
   ml.meanModeMedian()
   ml.DataDistribution()
   ml.hist_Uniform()
   ml.hist_Normal()
   ml.histBigData()
   ml.randomDataDistribution()
   ml.ScatterPlot()
   
   ml.linearRegression()
   ml.lr_badFit()

   ml.polynomialRegression()
   ml.pr_badfit()
   '''

def main_2():
    mlmr = MachineLearningMR("Multiple regression using pandas")
    mlmr.printName()
    mlmr.multipleRegression()
    
    mlmr.scale()
    mlmr.train_test()

def main():
    #main_1()
    main_2()


if __name__ == "__main__":
   main()
