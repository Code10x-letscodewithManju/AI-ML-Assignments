def run_fizzbuzz(start=1, end=50):
    counts = {"Fizz": 0, "Buzz": 0, "FizzBuzz": 0}

    for num in range(start, end + 1):
        result = ""

        if num % 3 == 0:
            result += "Fizz"
        if num % 5 == 0:
            result += "Buzz"

        if result == "":
            print(num)
        else:
            print(result)
            counts[result] += 1

    return counts


def show_summary(counts):
    print("\n--- Summary ---")
    for key, value in counts.items():
        print(f"{key}: {value}")


counts = run_fizzbuzz()
show_summary(counts)




"""

output:

1
2   
Fizz
4   
Buzz
Fizz
7   
8   
Fizz
Buzz
11  
Fizz
13
14
FizzBuzz
16
17
Fizz
19
Buzz
Fizz
22
23
Fizz
Buzz
26
Fizz
28
29
FizzBuzz
31
32
Fizz
34
Buzz
Fizz
37
38
Fizz
Buzz
41
Fizz
43
44
FizzBuzz
46
47
Fizz
49
Buzz

--- Summary ---
Fizz: 13
Buzz: 7
FizzBuzz: 3

"""