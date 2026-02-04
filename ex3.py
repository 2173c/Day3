import numpy
list=[1,2,2,3,4,5]
print("original list",list)

list.append(6)
print("after append ",list)

list.extend([7,8])
print("after extend",list )

list.remove(8)
print("after remove",list)

list.pop()
print("after pop",list)

pos=list.index(1)
print("index value",pos)

cnt=list.count(2)
print("count of 2:",cnt)

list.reverse()
print("after reverse",list)



