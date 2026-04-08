d = {}


def load_data():
    global d
    with open("./measurements.txt", mode="r") as file:
        for line in file:
            station, val = line.split(";")
            val = float(val)
            if station in d:
                # "Montreuil": [1, 2, 3],
                d[station].append(val)
            else:
                d[station] = [val]


def find_mmm(li: list) -> tuple:
    min = mean = max = li[0]
    sum = 0
    for val in li:
        if val > max:
            max = val
        elif val < min:
            min = val
        sum += val

        mean = round((sum / len(li)), 1)
    return min, mean, max


def process_mmm(d: dict):
    for key in d.keys():
        li = d[key]
        # after processing
        # update from list of temperatue measurements to tuple of min,mean,max
        # dict would look like this {"key": (min, mean, max)}
        d.update({key: find_mmm(li)})


load_data()
process_mmm(d)
# for 100000000 rows (100 mil)
# real    1m38.198s
# user    1m34.074s
# sys     0m3.444s
