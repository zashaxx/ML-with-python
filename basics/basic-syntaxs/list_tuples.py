list1 = [0,1,2,3]
print (list1[3], list1[-1] ,list1[0])

print(list1[0])

list2 =list1
list2.append(['0', '5'])
print (list2)

B = ["a","b", "c"]
print (B[1:])

S ={"a" , "z" , "c"}
U= {"a", "m", "z"}

print(U.union(S))

print(S & U)

D = {'a':0,'b':1,'c':2}
print (D.values())

E = {'a':0,'b':1,'c':2} 
print(D['b'])

Dict={"A":1,"B":"2","C":[3,3,3],"D":(4,4,4),'E':5,'F':6}
print(Dict["D"])