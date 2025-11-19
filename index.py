def findElements(list1,list2):
    common=[]
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    return common
list1=[1,2,3,4]
list2=[3,4,5,6]
print("Elements in both lists")
Elements=findElements(list1,list2)
print(Elements)