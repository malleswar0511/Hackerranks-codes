# Enter your code here. Read input from STDIN. Print output to STDOUT
name_count = int(input().strip())

phone_book = {}


for _ in range(name_count):
    name, number = input().strip().split()
    phone_book[name] = number

try:
    while True:
        query = input().strip()
        if query in phone_book:
            print(f"{query}={phone_book[query]}")
            
        else:
            print("Not found")
except EOFError:
    pass
