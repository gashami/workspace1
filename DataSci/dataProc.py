# importing important Libraries

import pandas as pd
import scipy
import numpy
from sklearn.preprocessing import MinMaxScaler
from scipy import stats
from numpy import np
import seaborn as sns
import matplotlib.pyplot as plt



def diabetesFun():
    # 2. load the dataset
    df_diabetes = pd.read_csv('data_diabetes.csv')
    #check the data info
    diabetes_info = df_diabetes.info()
    diabetes_head = df_diabetes.head()
    diabetes_tail = df_diabetes.tail()
    null_sum = df_diabetes.isnull().sum()
    # 3. Statical Analysis using discribe() function
    stat_analysis = df_diabetes.describe()

    # z- score
    z = np.abs(stats.zscore(df_diabetes['Age']))
    print(z)
    print(diabetes_info)
    print(diabetes_head)
    print(diabetes_tail)

    print(null_sum)
    print(stat_analysis)


def titanicFun():
    df_titanic = pd.read_csv('titanic.csv')
    titanic_info = df_titanic.info()
    titanic_head = df_titanic.head()
    titanic_tail = df_titanic.tail()
    
    ages = df_titanic['Age']
    ages_sex = df_titanic[['Age', 'Sex']]
    shape = ages.shape

    above_age_35 = df_titanic[df_titanic['Age'] > 35]
    age_no_na = df_titanic[df_titanic['Age'].notna()]
    adult_names_1 = df_titanic.loc[df_titanic['Age'], 'Name']
    adult_names = df_titanic.loc[df_titanic['Age'] > 35, 'Name']
    
    '''
    print(titanic_info)
    print(titanic_head)
    print(titanic_tail)

    print(ages)
    print(ages_sex)

    print(shape)
    '''

    print(above_age_35)
    print(age_no_na)

    print(adult_names_1)

    print(adult_names)

def dataCorrelation():
    df = pd.read_csv('data_relation.csv')
    print(f'Tuple of diamention {df.shape}')
    print(df.corr())
    print(df.describe())

    #print(df.pivot(index='Duration', columns='Pulse', values='Calories'))
    #print(df.pivot(columns='Pulse'))

    #df.plot()
    #df.plot(kind='scatter', x='Duration', y='Calories')
    #df.plot(kind='scatter', x='Duration', y='Maxpulse')
    #df.plot(kind='pie', x='Duration', y='Maxpulse')
    #df.plot(kind='hist', x='Duration', y='Maxpulse')
    print(df.size)
    print(df.columns)

    #print(df.values)
    #print(df.loc())
    #df.plot(x='Duration', y='Maxpulse')
    #plt.show()

def main():
    # diabetesFun()
    #titanicFun()

    dataCorrelation()


if __name__=='__main__':
    main()