4000.0
2701.0
10000.0 5000.00
6000.0 800.00
250.00

John Smith
Diana Ross
Gopal Singh
David Copperfield
Jane Gedds

VDIT
TDIT
EES4200
ECB3244
ENE3101

500.00
600.00

4000.0






f = open('student.txt', 'r')   # open the file in read mode

for line in f:                 # read one line at a time
    words = line.split()       # break the line into pieces
    fName = words[0]           # first name
    sName = words[1]           # last name
    fee = float(words[3])      # total fee
    advance = float(words[4])  # advance paid
    due = fee - advance        # calculate balance
    print(f'{fName+" "+sName:<20} {due:>10.2f}')  # format nicely
