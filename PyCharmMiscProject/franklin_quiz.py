score = 0
print("Franklin's Quiz")
print("Q1: What's the capital of India?: ")
ans1 = input().lower()
if ans1 == "new delhi":
    score += 1
    print("Correct!")
else:
    print("Wrong!")
print(f"Score: {score}/1")
input("ready for the next quiz?: ")
if"yes":
    print("Q2: which is the longest river in india?: ")
ans2 = input().lower()
if ans2 == "ganga":
    score += 1
    print("Correct!")
else:
    print("Wrong!")
print(f"Score: {score}/2")
input("ready for the next quiz?: ")
if "yes":
    print("Q3: who is the current president of USA?: ")
ans3 = input().lower()
if ans3 == "donald trump":
    score += 1
    print("Correct!")
else:
    print("Wrong!")
print(f"Score: {score}/3")