nums = [1,2,5,6,8,9,7,5,6,3,2,1,4,5,7,5,6,9,5]
names = ["Sai","Om","Soham"]

#for index , num in enumerate(nums):
#    print(index,num)
#enumerate() returns an iterator that produces tuples containing (index, value).

for name,num in zip(nums,names):
    print(num,name)