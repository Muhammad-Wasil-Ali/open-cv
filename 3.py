list=[12,34,54,6,46,14,21]



def minElem(list):
    min=list[0]
    for i in range(len(list)):
      if(min>list[i]):
          min=list[i]
    return min

print(minElem(list))

def maxElem(list):
    max=list[0]
    for i in range(len(list)):
      if(max<list[i]):
          max=list[i]
    return max

print(maxElem(list))