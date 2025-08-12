# PART 1
def bridge_repair_BruteForce(A, target):
    # get all combos, try all combos, stop when we find a match, return 0 if no match found
    import itertools
    OPS = ['+','*']
    POSITIONS = len(A) - 1
    OP_COMBS = itertools.product(OPS, repeat=POSITIONS) # all combinations of operators in positions

    # check each combination of operators
    for comb in OP_COMBS:
        val = A[0] #start with first number
        for pos in range(POSITIONS):
            if comb[pos]=='+':
                    val += A[pos+1]
            elif comb[pos]=='*':
                    val *= A[pos+1]
            
            if val > target: # we ever exceed target, we cant reach it in this comb since ops increase value
                  break
            
        # return target value if can match target
        if val == target:
              return target
        
    return 0 # return if not

def bridge_repair_BFS(A, target):
    # try operators level by level(pos by pos), only proceed to levels below or at target, stop when the last level has a match, check till queue empty, return 0 if queue empty and no match found
    from collections import deque
    Q = deque([(A[0], 0)])
    POSITIONS = len(A)-1
    while Q:
        val, pos = Q.pop()
        if val > target: # no need to proceed to next level here
             continue
        if pos == POSITIONS: # check if we have a match
            if val == target:
                return target
        else: # we can go deeper
            Q.appendleft((val+A[pos+1], pos+1))
            Q.appendleft((val*A[pos+1], pos+1))

    return 0 # we emptied the queue and found no match
    
def bridge_repair_DP(A, target):
    # keep sets of results so far in each cell of an N by N matrix. Going down the matrix we multiply, going right we add, otherwise, the cell is the set union of the cells above and to the left, return whether target is in set of the cell in the bottom right of the matrix once filled.
    N = len(A)
    calibrations = [ [0]*N for _ in range(N) ] # matrix
    # initialise matrix with numbers in sets
    calibrations[0][0] = {A[0]}
    currSum, currProd = A[0], A[0]
    for i in range(1, N):
        currSum, currProd = currSum + A[i], currProd * A[i]
        calibrations[0][i], calibrations[i][0] = {currSum}, {currProd} 
    
    for row in range(1, N):
        for col in range(1, N):
            if row==col: # union from left and above
                calibrations[row][col] = calibrations[row-1][col] | calibrations[row][col-1]
            elif col > row: # going right, we want to add the next number to all values in the set to the left, dont add if already exceed target
                calibrations[row][col] = { number + A[col] for number in calibrations[row][col-1] if number <= target}
            elif row > col: # going down, we want to multiply the next number to all values in the set above, dont add if already exceed target
                calibrations[row][col] = { number * A[row] for number in calibrations[row-1][col] if number <= target}

    # if target is in final set return target otherwise 0
    if target in calibrations[N-1][N-1]: 
        return target
    else:
        return 0
            



# PART 2
def concat(a,b): # will use the '|' char to represent this operation
     return int(str(a)+str(b))

def bridge_repair2_BruteForce(A, target):
    # same idea as before just with another operator
    import itertools
    OPS = ['+','*','|']
    POSITIONS = len(A) - 1
    OP_COMBS = itertools.product(OPS, repeat=POSITIONS) # all combinations of operators in positions

    # check each combination of operators
    for comb in OP_COMBS:
        val = A[0] #start with first number
        for pos in range(POSITIONS):
            if comb[pos]=='+':
                val += A[pos+1]
            elif comb[pos]=='*':
                val *= A[pos+1]
            elif comb[pos]=='|':
                val = concat(val,A[pos+1])
            
            if val > target: # we ever exceed target, we cant reach it in this comb since ops increase value
                  break
            
        # return target value if can match target
        if val == target:
              return target
        
    return 0 # return if not

def bridge_repair2_BFS(A, target):
    # same idea as previous, now just include a third item to add to the queue
    from collections import deque
    Q = deque([(A[0], 0)])
    POSITIONS = len(A)-1
    while Q:
        val, pos = Q.pop()
        if val > target: # no need to proceed to next level here
             continue
        if pos == POSITIONS: # check if we have a match
            if val == target:
                return target
        else: # we can go deeper
            Q.appendleft((val+A[pos+1], pos+1))
            Q.appendleft((val*A[pos+1], pos+1))
            Q.appendleft((concat(val, A[pos+1]), pos+1))

    return 0 # we emptied the queue and found no match

def bridge_repair2_DP(A, target):
    # same idea with an optimisation, we can use an [1D] array instead of a 3d matrix. it doesnt matter how(ops used) to reach a particular value, we can just add all possible next values to the next cell set.
    N = len(A)
    calibrations = [0] * N # 1D array
    # initialise matrix with numbers in sets
    calibrations[0] = {A[0]}

    for pos in range(1, N):
        next_vals = set()
        for number in calibrations[pos-1]:
            if number <= target:
                next_vals.add(number + A[pos])
                next_vals.add(number * A[pos])
                next_vals.add(concat(number, A[pos]))
              
        calibrations[pos] = next_vals
         
    # if target is in final set return target otherwise 0
    if target in calibrations[N-1]: 
        return target
    else:
        return 0
    


# test
'''
a = [1,2,3] 
out1, out2, out3, out4, out5 = bridge_repair_BruteForce(a, 6), bridge_repair_BruteForce(a, 9), bridge_repair_BruteForce(a, 5), bridge_repair_BruteForce(a, 12), bridge_repair_BruteForce(a, 0)
print(out1, out2, out3, out4, out5)

out1, out2, out3, out4, out5 = bridge_repair_BFS(a, 6), bridge_repair_BFS(a, 9), bridge_repair_BFS(a, 5), bridge_repair_BFS(a, 12), bridge_repair_BFS(a, 0)
print(out1, out2, out3, out4, out5)

out1, out2, out3, out4, out5 = bridge_repair_DP(a, 6), bridge_repair_DP(a, 9), bridge_repair_DP(a, 5), bridge_repair_DP(a, 12), bridge_repair_DP(a, 0)
print(out1, out2, out3, out4, out5)


out1, out2, out3, out4, out5 = bridge_repair2_BruteForce(a, 6), bridge_repair2_BruteForce(a, 9), bridge_repair2_BruteForce(a, 5), bridge_repair2_BruteForce(a, 12), bridge_repair2_BruteForce(a, 0)
out6, out7, out8, out9, out10 = bridge_repair2_BruteForce(a, 33), bridge_repair2_BruteForce(a, 23), bridge_repair2_BruteForce(a, 15), bridge_repair2_BruteForce(a, 36), bridge_repair2_BruteForce(a, 123)
out11 = bridge_repair2_BruteForce(a, 200)
print(out1, out2, out3, out4, out5, out6, out7, out8, out9, out10, out11)

'''

f = open('input.txt', 'r')
lines = f.readlines()
total_calibration, CHECK1, CHECK2 = 0, 0, 0 #part 1
total_calibration2, CHECK3, CHECK4 = 0, 0, 0 #part 2

# parse lines to get input, track calibration results
for line in lines:
    all_input = line.strip().split()
    target = int(all_input[0].strip(':'))
    numbers = [ int(number) for number in all_input[1:]]

    # part 1
    #   total_calibration += bridge_repair_BruteForce(numbers, target)
    #   CHECK1 += bridge_repair_BFS(numbers, target)
    CHECK2 += bridge_repair_DP(numbers, target) #part1
      
    # part 2
    #   total_calibration2 += bridge_repair2_BruteForce(numbers, target)
    #   CHECK3 += bridge_repair2_BFS(numbers, target)
    CHECK4 += bridge_repair2_DP(numbers, target)


# part 1
# print(total_calibration, CHECK1, CHECK2, total_calibration==CHECK1==CHECK2)
print(CHECK2)

# part 2
# print(total_calibration2, CHECK3, CHECK4, total_calibration2==CHECK3==CHECK4)
print(CHECK4)

f.close()