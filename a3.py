# 1) Take an integer input from the user and store it in `num`.
#    Also copy the same value into `t` for digit counting.
num = int(input("enter a number"))

t = num

# 2) Initialize `numLen = 0` to count the number of digits.
numLen = 0

# 3) Count the digits using a loop.
while t > 0:
    numLen += 1
    t = int(t / 10)

# 4) Check if the number has at least 4 digits.
if numLen >= 4:
    numLen = int(numLen / 2)
    chk = 0

    # Extract the two middle digits from right to left.
    while num > 0:
        rem = num % 10
        if chk == numLen:
            midOne = rem
        elif chk == numLen - 1:
            midTwo = rem

        num = int(num / 10)
        chk = chk + 1

    # 7) Multiply the two middle digits.
    prod = midOne * midTwo

    # 8) Print the product in the required format.
    print("Product of Mid digits (" + str(midOne) + " * " + str(midTwo) + ") = " + str(prod))
else:
    print("It's not a 4 or more than 4-digit number!")
   
# 5) If the number has 4 or more digits:
#    a) Set `numLen = int(numLen/2)` to locate the middle positions
#    b) Initialize `chk = 0` to track the digit index while extracting digits

# 6) Extract digits from right to left:
#    a) Repeat while `num > 0`
#    b) Get the last digit using `rem = num % 10`
#    c) If `chk == numLen`, store this digit as `midOne`
#    d) Else if `chk == (numLen - 1)`, store this digit as `midTwo`
#    e) Remove the last digit using `num = int(num/10)`
#    f) Increase `chk` by 1

# 7) Multiply the two middle digits:
#    `prod = midOne * midTwo`

# 8) Print the product in the required format:
#    "Product of Mid digits (midOne * midTwo) = prod"