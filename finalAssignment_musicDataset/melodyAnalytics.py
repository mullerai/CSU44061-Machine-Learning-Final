lines = []

notes = {
    "C": 0,
    "c": 0,
    "D": 0,
    "d": 0,
    "E": 0,
    "F": 0,
    "f": 0,
    "G": 0,
    "g": 0,
    "A": 0,
    "a": 0,
    "B": 0,
    "R": 0
}

with open("inputMelodiesAugmented.txt", "r") as f:
    data = f.read()
    lines = data.split("\n")

for l in lines:
    for c in l:
        notes[c] += 1

length = len(lines)-1
meanLength = sum([len(l) for l in lines])/length

print("Melodies: ", length)
print("Mean melody length: ", meanLength)