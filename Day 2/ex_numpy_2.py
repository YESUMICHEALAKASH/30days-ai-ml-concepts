import numpy as np
import time
import random
import math
a = random.randint(1, 10)
b = random.randint(1, 10)

print("Solve this:")
print(a, "+", b)
print("⏳ You have 5 seconds!")

start = time.time()

answer = int(input("Your answer: "))

end = time.time()
time_taken = round(end - start,2)

# Check answer
if answer == a + b:
    if time_taken <= 5:
        print("🏆 Correct! BEST SCORE 🎉")
    else:
        print("✅ Correct, but too slow 😅")
else:
    print("❌ Wrong answer")

print("⏱ Time taken:", time_taken, "seconds")
