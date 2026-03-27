def enlarge():
    new = ""
    signal = ""
    dimensions = ""


    with open("signal.txt", "r") as f:
         s = f.read()

    dimensions_and_signal = s.split('\n')

    for i in dimensions_and_signal:

        try:
            r = i.split()
            for k in r:
                l = int(k)
        except Exception:
            signal += i
        else:
            dimensions += " " + i
    
    height, width, scale = dimensions.split()
    height, width, scale = int(height), int(width), int(scale)
    m = 1
    for i in signal:
            new = new + (i * scale)
            if m == 4:
                 new = new + " "
                 m = 0
            m += 1

    splitnew = new.split()
    finalnew = ""
    for i in splitnew:
        for x in range(scale):
             finalnew = finalnew + i + '\n'
        
    print(finalnew)
enlarge()


