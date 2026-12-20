def Summation(values):
    Sum = 0
    for x in values:
            Sum = Sum + x
    
    return Sum
   
def main():
    Data = []

    Size = int(input("Enter number of elements: "))

    print("Enter elements: ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Ans = Summation(Data)

    print("Summation is : ",Ans)


if __name__=="__main__":
    main()
