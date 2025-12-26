
import sys
import matplotlib
matplotlib.use('Agg')
import numpy

import matplotlib.pyplot as pit
from sklearn.metrics import r2_score
numpy.random.seed(2)

from sklearn import tree
from sklearn.tree import DecisionTreeClassifier

import pandas

df = pandas.read_csv("data_decision.csv")

# To make a decision tree, all data has to be numerial

d = {'UK' : 0, 'USA' : 1, 'N' : 2}
df['Nationality'] = df['Nationality'].map(d)
d = {'YES' : 1, 'NO' : 0}
df['Go'] = df['Go'].map(d)

# We have to separate the feature columns from target columns (x is feature while y is target)
features = ['Age', 'Experience', 'Rank', 'Nationality']
 
x = df[features]
y = df['Go']
 
dtree = DecisionTreeClassifier()
dtree = dtree.fit(x,y)
tree.plot_tree(dtree, feature_names=features) 
 

