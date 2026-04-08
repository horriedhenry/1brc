def process():
    d = {}
    # calculate while reading file
    with open("./measurements.txt", mode="r") as file:
        for line in file:
            station, val = line.split(";")
            val = float(val)
            if station in d:
                # "Montreuil": (min, mean, max, count)
                min, mean, max, count = d[station]
                # increment count
                d[station][3] += 1
                # compare min, max against val
                if val > max:
                    max = val
                elif val < min:
                    min = val
                mean += val
                mean = mean / count
                d[station] = [min, mean, max, count]

            else:
                # (min, mean, max, count) initially just assign val
                d[station] = [val, val, val, 1]
    return d


dict_ = process()
print(dict_.keys())
