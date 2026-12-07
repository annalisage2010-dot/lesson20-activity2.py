scores = [3,7,5,4,6,8,2,9,1]
input("List:" +str(scores) + "n=9 linear search-checks left to right. Press enter to run")
target = int(input("Enter a target number to search for: "))
input("Searching for " + str(target) + ". Press enter to run")
steps = 0
for score in scores:
    steps += 1
    if score == target:
        break
print("target=", target, "found at position", steps, "checks:", steps)
input ("All three cases.Press Enter")
print("Best O(n), Average O(n), Worst O(n) -> Big O= worst = O(n) ")