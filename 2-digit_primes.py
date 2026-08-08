# ===============================================
#         PRINTING ALL 2 DIGIT PRIMES 
#================================================

# STEP 1__ Setting a range and count:

for num in range(10,100):
    count = 0
# STEP 2__ Cheking primes in the range(10-100):

    for i in range(1, num+1):
        if num % i == 0:
            count +=1
# STEP 3__ Printing prime number in the setted range(10-100):

    if count == 2:
        print(num)

