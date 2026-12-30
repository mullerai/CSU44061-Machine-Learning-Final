from random import randint

REST_FREQUENCY = 0.08

lines = []

notes = [
    "C",
    "c",
    "D",
    "d",
    "E",
    "F",
    "f",
    "G",
    "g",
    "A",
    "a",
    "B"
]

with open("inputMelodiesAugmented.txt", "r") as f:
    data = f.read()
    lines = data.split("\n")

# Key Changes
def keyShift(m, n):
    m = list(m)
    newMelody = []
    for note in m:
        if note == "R":
            newMelody.append("R")
            continue
        i = notes.index(note)
        newMelody.append(notes[(i+n) % len(notes)])
    return "".join(newMelody)

# Melody Rotation
def rotateMelody(m, n):
    m = list(m)
    newMelody = ["" for i in range(0, len(m))]
    for i in range(0, len(m)):
        newMelody[i] = m[(i+n) % len(m)]
    return "".join(newMelody)

# Melody Reversal
def reverseMelody(m):
    return m[::-1]

# Rest Insertion
def restInsertion(m, n):
    m = list(m)
    for i in range(0, n):
        m.insert(randint(0, len(m)), "R")
    return "".join(m)

augmentedMelodies = open("augmentedMelodies.txt", "w+")
for melody in lines:
    if len(melody) == 0:
        continue
    newMelodies = []
    for i in range(0, 10):
        newMelodies.append(rotateMelody(melody, randint(1, len(melody))))
    for i in range(0, 5):
        newMelodies.append(keyShift(melody, randint(1, len(notes))))
    newMelodies.append(reverseMelody(melody))
    for i in range(0, 10):
        newMelodies.append(restInsertion(melody, int(REST_FREQUENCY*len(melody))))
    for m in newMelodies:
        augmentedMelodies.write("{}\n".format(m))

augmentedMelodies.close()