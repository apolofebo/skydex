import csv

ids = {s["source_id"] for s in csv.DictReader(open("apo1_match.csv"))}
with open("orbits.csv") as f, open("parents.csv", "w") as o:
    o.write(next(f))
    for l in f:
        if l.split(",")[0] in ids:
            o.write(l)
