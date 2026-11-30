# You can remove 'pass' if you written code in the function
# Do NOT use .append() or .pop() inside Enqueue() and Dequeue() - move the pointers yourself.

# Exercise 1
Queue = [-1, -1, -1, -1, -1]
HeadPointer = -1
TailPointer = -1
NumberItems = 0
# Write code here to fill Queue with 5 elements, all -1


def IsEmpty():
    return NumberItems == 0

def IsFull():
    return NumberItems == 5

# Exercise 2
def Enqueue(Data):
    global TailPointer, HeadPointer, NumberItems
    if IsFull():
        return False
    if IsEmpty():
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer += 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems += 1
    return True

# Exercise 3
def Dequeue():
    global HeadPointer, TailPointer, NumberItems
    if IsEmpty():
        return -1
    Data = Queue[HeadPointer]
    HeadPointer += 1
    if HeadPointer == 5:
        HeadPointer = 0
    NumberItems -= 1
    if NumberItems == 0:
        HeadPointer = -1
        TailPointer = -1
    return Data
# Exercise 4
def Peek(Data):
    global TailPointer, HeadPointer, NumberItems
    if IsFull():
        return False
    if IsEmpty():
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer += 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems += 1
    return True

def ShowQueue():
    if IsEmpty():
        return ""
    Result = ""
    Index = HeadPointer
    for x in range(NumberItems):
        if Result != "":
            Result += " "
        Result += str(Queue[Index])
        Index += 1
        if Index == 5:
            Index = 0
    return Result


# Exercise 5
def Playlist(Songs, Plays):
    global HeadPointer, TailPointer, NumberItems, Queue
    # Reset the queue
    Queue = [-1, -1, -1, -1, -1]
    HeadPointer = -1
    TailPointer = -1
    NumberItems = 0
    # Add songs to the queue
    for Song in Songs:
        Enqueue(Song)
    PlayedSongs = []
    # Play songs
    for x in range(Plays):
        Song = Dequeue()
        if Song == -1:
            break
        PlayedSongs.append(Song)
        Enqueue(Song)
    return PlayedSongs
