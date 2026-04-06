Christian Luddy - 83604101

To Run use `python .\src\main.py` where it will then prompt for a input file, ex: `data/example.in`

The output will then be located in the .out file corresponding to your input, ex: `data/example.out`

The algorithm assumes a valid value associated with every char in the strings. 

Question 1
![Q1 Chart](chart.png)

Question 2

OPT(i,j) = max value for common subsequence for string A[1...i] and B[1...i]
OPT(0,j) = 0
OPT(i,0) = 0

OPT(i,j) = 0 when i or j is 0

OPT(i,j) = OPT(i-1,j-1) + value of A[i] when A[i]==B[i]

OPT(i,j) = max{OPT(i-1,j), OPT(i,j-1)} when A[i]!=B[i]

This is correct because for base cases one of the string is empty so there cant be a matching char for the sub sequence so the value must be 0. When there is a matching char in the sub sequence as in case 2 when char ai = bi, the value is the value of the current char + the optimal value of the rest of the string after that char point since its been used, and finally for case 3 if they arent the same, calculate the max value between increasing the string a width or string b width. 

Question 3

A,B = strings
i,j = length of A and B
V = values

for all i
    opt[i,0] = 0
for all j
    opt[0,j] = 0

for all i
    for all j
        if A[i] == B[i]
            opt[i,j] = opt(i-1,j-1) + v[A[i]]
        else
            opt[i,j] = max(opt(i-1,j), opt(i,j-1))

Running time is i*j, or len(A)*len(B)