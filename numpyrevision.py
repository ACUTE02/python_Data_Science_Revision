'''It will give perfect rectangle'''
import numpy as np
# y=np.array([1,2,3,'a',"Ayushmaan"])
# print(y)


# l=[]
# for i in range(1,5):
#     j=int(input("enter the number="))
#     l.append(j)
# print(np.array(l))
# print(y.ndim)


# a=np.array([[1,2,3,4],[5,6,7,9]])
# a=np.array([2,1,3,4],ndmin=64)
# print(a)
# print(a.ndim) 
 

# ar_zeros=np.zeros((3,4))
# print(ar_zeros)
# ar_zeros2=np.ones((3,4))
# print(ar_zeros2) 
# ar_range=np.arange(1,7,2,dtype=float)
# print(ar_range)
# a_diagonal=np.eye(4)
# print(a_diagonal)
# c=np.random.randint(5,80,7)
# print(c)

'''we can do "add,subtract ,divide ,multiply,%,**,1/a" 
using np.(add(a,b),subtract(a,b),mutiply(a,b),divide(a,b),mod(a,b),power(a,b),reciprocal(a)) 
The Magic of "Stretching" (Broadcasting) hogi if size differnent hogi toh 
'''

'''ARITHMETIC FUNCTIONS'''
#0-column 1-row
# a=np.array([12,23,345,1223,5767,12366])
# c=np.array([[2,4,8],[7,8,9]])
# print(np.min(a))
# print(np.max(a))
# print(np.argmin(a))
# print(np.argmax(a))
# print(np.sqrt(a))
# print(np.sin(a))
# print(np.cos(a))
# print(np.min(c,axis=0)) 
# print(np.min(c,axis=1)) 
# print(np.sqrt(c))
# print(np.cumsum(a)) 
# new term have previous element ka sum  hoga 


'''reshape and shape in numpy '''
# a=np.array([[1,2,3,4]])
# b=np.array([1,2,3,4],ndmin=5)
# print(np.shape(a))
# print(np.shape(b))

#2-D
# var1=np.array([1,2,3,4,5,6])
# print(var1)
# print(var1.ndim)
# x=var1.reshape(2,3)
# print(x)
# print(x.ndim)

#3-D one 
# var3=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# print(var3)
# print(var3.ndim)
# y=var3.reshape(2,3,2)
# print(y)
# print(y.ndim)
# o=y
# print(o.reshape(-1))

'''broadcasting Broadcasting in NumPy happens automatically, but only if the arrays follow a very strict set of rules.

If they break the rules, NumPy will throw a ValueError: operands could not be broadcast together.

Here is the exact step-by-step logic NumPy uses to decide if broadcasting can happen.

The Golden Rule of Broadcasting
They are exactly the same number.

One of them is the number 1.'''

'''INDEXING AND SLICING '''
# s=np.array([[1,2,3],[4,5,6]])
# print(s[0][1])
# print(s[0,2])

# slicing start(inlcude) :stop(not include):step
# ss=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(ss[2,0:])

'''iteration'''
# a=np.array([[1,2,3,4],[5,6,7,8]])
# for i in a:
#     for j in i:
#         print(j)
# same cheez hum kar sakte hai using these
# for i in np.nditer(a):
#     print(i)

# for i,d in np.ndenumerate(a):
#     print(i,d)

'''view and copy '''
# a=np.array([[1,2,3,4],[5,6,7,8]])
# v=a.copy()
# m=a.view()
# print(v)
# print()
# print(m)
# a[1][1]=123
# print("after change")
# print(v)
# print()
# print(m)

'''joining and spliting '''
# vr=np.array([[1,2,3],[4,5,6]])
# vr1=np.array([[9,8,7],[12,42,77]])
# # ar_new=np.concatenate((vr,vr1),axis=0)
# ar_new=np.concatenate((vr,vr1),axis=1)
# print(ar_new)

'''we can also use stack function and there are different mode in it like 
np.hstack-row ke along 
np.vstack-column ke along 
np.dstack-height ke along '''


'''Spliting array'''
# a=np.array([[1,2,3,4],[5,6,7,8],[23,45,68,123]])
# a_1=np.array_split(a,2)
# a_1=np.array_split(a,3,axis=1)
# print(a_1)
# print(type(a_1))

'''FUNCTION OF NUMPY '''
'''SEARCH'''
# var1=np.array([165,20,4,6,8,2,348,48])
#np.where(condition, value_if_true, value_if_false)
# x=np.where(((var1%2)==0),var1,44)
# print(x) # it will return index  

'''search sort  and sort'''
# arr = np.array([10, 20, 20, 30, 40])
# left_index = np.searchsorted(arr, 25, side='left')
# print("Left side index:", left_index)
# right_index = np.searchsorted(arr, 25, side='right')
# print("right side index:", right_index)
# p=np.array([23,12,11,45,78,1,3,2,46,67,24,6])
# x=np.sort(p)
# print(x)

'''shuffle'''
# var=np.array([1,2,3,4,5])
# np.random.shuffle(var)
# print(var)
# var = np.array([1, 2, 3, 4, 5])
# x = np.random.permutation(var)  # This returns a shuffled COPY

# print(x)    # [2 4 1 5 3]
# print(var)  # [1 2 3 4 5] (Original remains intact!)
'''unquie'''
# a=np.array([1,2,7,2,2,2,2,98,4,5,5,5,7,7,98,0,4])
# x=np.unique(a,return_counts=True)
# print(x,type(x))
'''reshape and resize '''
                            #reshape      resize 
'''Changes origina  array----	No	      Yes
Returns new array---------------Yes	      Usually modifies same array
Total elements must match-----	Yes	      No
Can add/remove elements------	No	      Yes'''
# reshape() usually creates a view, not a copy.
# a = np.array([1,2,3,4])
# b = a.reshape(2,2)
# c = np.resize(a, (3,3))
# print(b)
# print()
# print(c)


'''Flatten
Purpose: Collapses a multi-dimensional array into 1D.

Key Feature: It creates a physical copy. Changing the new array won't hurt the old one.

Ravel
Purpose: Collapses a multi-dimensional array into 1D.

Key Feature: It creates a view (reference). It is faster, but changing it modifies the original array.'''
# original = np.array([[10, 20], [30, 40]])
# FLATTEN: Creates a separate copy
# flat_copy = original.flatten(order="C")
# flat_copy[0] = 999
# print("Original after Flatten change:",flat_copy,original) # Still 10 (Safe)

# RAVEL: Creates a view (points to the same memory)
# ravel_view = original.ravel(order="C")
# ravel_view[0] = 999
# print("Original after Ravel change:", original[0, 0],ravel_view)   # Now 999 (Modified!)

'''insert'''
# var=np.array([1,2,3,4,5])
# v=np.insert(var,(0,1),3434343)
# print(v)
var=np.array([[1,2,3,4,5],[6,7,8,9,10]])
# v=np.insert(var,2,212,axis=1)
# print(v)
# g=np.append(var,[[44,45]],axis=1)
# print(g)
'''DELETE'''
var = np.array([[1, 2, 3], 
                [4, 5, 6], 
                [7, 8, 9]])

v_rows = np.delete(var, 1, axis=0)

print(v_rows)


