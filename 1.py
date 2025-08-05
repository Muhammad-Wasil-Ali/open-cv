val=[1000,500,100,50,10,5,1]
sym=["M","D","C","L","X","V","I"]



def intToRoman(num):
    roman=""

    i=0

    while num>0:
        for _ in range(num//val[i]):
            roman+=sym[i]
            num-=val[i]

        i+=1
    

    return roman


print(intToRoman(3749))


print(300//1000)