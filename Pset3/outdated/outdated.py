monthn=[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]


while True:
    try:
        uinput=input("Date: ")
        uinput = uinput.replace(",", "").replace(" ", "/")
        slist=uinput.split("/")

        if len(slist)!=3 :
            raise ValueError

        month=slist[0].title()
        day = int(slist[1])
        year = int(slist[2])
        
        
        if day<=0 or day>31:
            raise ValueError

        try:
            mon_num = int(month)
            if 1 <= mon_num <= 12:
                print(f"{year}-{mon_num:02d}-{day:02d}")
                break
            else:
                raise ValueError
        except ValueError:
            if month in monthn:
                mon_num = monthn.index(month) + 1
                print(f"{year}-{mon_num:02d}-{day:02d}")
                break
            else:
                raise ValueError
            
    except ValueError:
        pass
