# the else block executes when the loop finishes normally, but does not execute if the loop terminates through break.

# No break
for i in range(3):
    print(i)
else:
    print("Completed")

# With break
for i in range(5):
    if i == 2:
        break
    print(i)
else:
    print("completed")

#This is particularly useful in searching algorithms:
nums = [10, 20, 30 ,40, 50]
target1 = 23
target2 = 40
def search(target, nums):
    for num in nums:
        if(num == target):
            print("Found")
            break
    else: print("Not found")

search(target1, nums)
search(target2, nums)
