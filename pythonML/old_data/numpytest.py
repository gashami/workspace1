import numpy
from scipy import stats
import matplotlib.pyplot as pit


speed = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 88]

ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]

x = numpy.mean(speed)             # mean
y = numpy.median(speed)           # media
z = stats.mode(speed)             # mode

sd = numpy.std(speed)            # standerd deviavtion
var = numpy.var(speed)           # variabce

per = numpy.percentile(ages, 75)  # Percentile


data_distribution = numpy.random.uniform(0.0, 5.0, 250)

big_data_distribution = numpy.random.uniform(0.0, 5.0, 100000)

normal_data_distribution = numpy.random.normal(5.0, 1.0, 100000)

random_data_distribution_x = numpy.random.normal(5.0, 1.0, 1000)
random_data_distribution_y = numpy.random.normal(10.0, 2.0, 1000)


x_axis = [5,7,8,7,2,17,2,9,4,11,12,9,6]

y_axis = [99,86,87,88,111,86,103,87,94,78,77,85,86]


#Linear Regression

slope, intercept, r, p, std_err = stats.linregress(x_axis, y_axis)
def myfunc(x_axis):
	return slope * x_axis + intercept

mymodel = list(map(myfunc, x_axis))


print("Relationship of x and y is : %5.3f. " %  r)
# Predict future Values

speed_at_10 = myfunc(10)

print('Let us predict the speed of 10 years old car. speed at 10 is %5.3f.  ' % speed_at_10)



print(x)
print(y)
print(z)

print(sd)
print(var)

print(per)


# print(data_distribution)

# pit.hist(data_distribution, 5)
# pit.show()


# pit.hist(big_data_distribution, 100)
# pit.show()

# pit.hist(normal_data_distribution, 100)
# pit.show()

# pit.scatter(x_axis, y_axis)
# pit.show()


#pit.scatter(random_data_distribution_x, random_data_distribution_y)
#pit.show()


pit.scatter(x_axis, y_axis)
pit.plot(x_axis, mymodel)
pit.show()

# ******************  Bad Fit data set **************************************

# Let create dataset where linear regression would not be the best method to predict future values

x_1 = [89,43,36,36,95,10,66,34,38,20,26,29,48,64,6,5,36,66,72,40]
y_2 = [21,46,3,35,67,95,53,72,58,10,26,34,90,33,38,20,56,2,47,15]

#slope

