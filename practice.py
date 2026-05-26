# # # # # # emp = {
# # # # # #     "id": 123,
# # # # # #     "name": "amar",
# # # # # #     "role": "devoloper"
# # # # # # }


# # # # # # emp["salary"] = 50000


# # # # # # for k, v in emp.items():
# # # # # #     print(k,v)

# # # # # # nums = [1,1,2,3,3,4]
# # # # # # print(set(nums))

# # # # # def greet():
# # # # #     print("hello")

# # # # # greet()

# # # # def add(a, b):
# # # #     return a+b

# # # # result = add(10, 4)
# # # # print(result)


# # # def add(*args):
# # #     total = 0
# # #     for num in args:
# # #         total += num
# # #     return total

# # # print(add(1,2,3,4,5))

# # def display(**kwargs):
# #     for key, value in kwargs.items():
# #         print(key, value)

# # display(name="amar", age=23, class_ = 6)


# x = 10

# def test():
#     x = 4
#     print(x)

# test()
# print(x)


# square =  lambda x : x * x

# print(square(5))

rows = 6

# for i in range(rows):
#     for j in range(rows - i - 1):
#         print(" ", end="")

#     for j in range(2 * i + 1):
#         print("*", end="")

#     print()


# for i in range(5):
#     x = "*"
#     x = x*i
#     print(f'{x: ^10}')

# for i in range(5):
#     x = '*'
#     x = x*(5-i)
#     print(f"{x: ^10}")

# user = int(input("Enter your age: "))

# if user >= 18:
#     print("eligible to vote")
    
# else:
#     print("not eligible")


# a = int(input("enter first number: "))
# b  = int(input("Enter seccond number: "))

# largest = max(a,b)


# if a == b:
#     print("both number are equal")

# else:
#     print(f"the largest number is: {largest}")

import tkinter as tk
from time import strftime


root = tk.Tk()

root.title("Floating clock")

root.attributes("-topmost", True)

root.configure(bg="black")

root.geometry("250x80")

root.overrideredirect(True)

clock_label = tk.Label(
    root,
    font = ("Segoe UI", 28, 'bold'),
    bg = "black",
    fg = "cyan"

)

clock_label.pack(expand=True)

def update_time():
    current_time = strftime("%H:%M:%S")
    clock_label.config(text = current_time)
    clock_label.after(1000, update_time)


def start_move(event):
    root.x = event.x
    root.y = event.y

def move_window(event):

    deltax = event.x - root.x
    deltay = event.y - root.y
    x = root.winfo_x() + deltax
    y = root.winfo_y()  + deltay
    root.geometry(f"+{x}+{y}")


root.bind("<Button-1>", start_move)
root.bind("<B1-Motion>", move_window)


update_time()

root.mainloop()