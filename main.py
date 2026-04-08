# "Montreuil": [1, 2, 3],
# "Someother place": [1, 2, 3],
d = {}


def load_data():
    global d
    with open("./measurements.txt", mode="r") as file:
        for line in file:
            station, val = line.split(";")
            val = float(val)
            if station in d:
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

        # TODO : maybe Truncate instead of round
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
# TODO : measure time it takes for 100k and 1billion rows with current implementation
process_mmm(d)

# test min, mean, max
# station = "Montreuil"
# example_station = d[station]
# print(example_station)
# print(find_mmm(example_station))
