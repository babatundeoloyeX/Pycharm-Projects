# Useful built-in Functions
def my_sum(L):
    total = 0 # do not use 'sum' as variable name
    for e in L:
        total += e
    return total

def my_min(L):
    if len(L) == 0:
        return None

    minimum = L[0] # do not use 'min' as a variable name
    for e in L:
        if e < minimum:
            minimum = e
    return minimum

if __name__ == "__main__":
    L1 = [10, 15, 2, 9, 7, 12]
    print(f"my_sum = {my_sum(L1)}")
    print(f"my_min = {my_min(L1)}")