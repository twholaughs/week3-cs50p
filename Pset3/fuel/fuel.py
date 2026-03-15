def check():
    while True:
        try:
            uinput=input("Fraction: ")
            nv=uinput.split("/")
            return float(nv[0])/float(nv[1])
        except:
            pass

    
value=check()
if value<0.01:
    print("E")
elif value>0.99:
    print("F")
else:
    print(f'{int(value*100)}%')