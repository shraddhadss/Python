def Summation(values):
    print("values from summation function: ",values)
    print(type(values))
   
def main():
    Data = []

    Size = int(input("Enter number of elements: "))

    print("Enter elements: ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Summation(Data)


if __name__=="__main__":
    main()
