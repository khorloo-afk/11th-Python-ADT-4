# You can remove 'pass' if you written code in the function
# Do NOT use .append() or .pop() inside Enqueue() and Dequeue() - move the pointers yourself.

# Exercise 1
Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0
# Write code here to fill Queue with 5 elements, all -1


def IsEmpty():
    for x in range(5):
        Stack.append(-1)
    return TopOfStack == -1
    


def IsFull():
    return TopOfStack == 0

# Exercise 2
def Enqueue(Data):
    global Queue, HeadPointer, TailPointer
    if TailPointer == 4:
        return False
    TailPointer = TailPointer + 1
    Queue[TailPointer] = Data
    if HeadPointer == -1:
        HeadPointer = 0
    return True


# Exercise 3
def Dequeue():
   global Queue, HeadPointer, TailPointer
   if HeadPointer == -1 or HeadPointer > TailPointer:
       return -1
   DataToReturn = Queue[HeadPointer]
   HeadPointer = HeadPointer + 1
   return DataToReturn

# Exercise 4
def Peek():
    if TopOfStack == -1:
    return -1
    return Stack[TopOfStack]


def ShowQueue():
    # Write your code here
    pass


# Exercise 5
def Playlist(Songs, Plays):
    # Write your code here
    pass

