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



# Exercise 3
def Dequeue():
   global Queue, HeadPointer, TailPointer
   if HeadPointer == -1 or HeadPointer > TailPointer:
       return -1
   DataToReturn = Queue[HeadPointer]
   HeadPointer = HeadPointer + 1
   return DataToReturn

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
    # Write your code here
    pass


# Exercise 5
def Playlist(Songs, Plays):
    # Write your code here
    pass

