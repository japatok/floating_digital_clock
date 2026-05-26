import sys


#using generator
def fibo_generator(n):
    a,b = 0,1

    for _ in range(n):
        print(f"Generating: {a}")

        yield a
        a, b = b, a+b

#using list

def fibo_list(n):
    fib_lis = []
    a,b = 0,1
    
    for _ in range(n):
        fib_lis.append(a)
        a, b = b, a+b

    return fib_lis


n = int(input("how many fibo number you want: "))

print("\nusing Generator")

fib_gen = fibo_generator(n)

for num in fib_gen:
    print(num)


print("\nusinglist")

fib_lst = fibo_list(n)
print(fib_lst)


print("\nmemoryuses")

print("Generator size", sys.getsizeof(fibo_generator(n)), "bytes")
print("List size", sys.getsizeof(fibo_list(n)), 'bytes')
        
