'''
psudocode
i.we need an a program that calculates the factorial of non-negative interger

'''
import time
def calculate_factorial(num):
  if num <= 0 and isinstance(num,int):
    return 'Number should not be less than 0 or equal to 0'
  factorail = 1

  for i in range(1,num+1):
    factorail *= i
    print(factorail)
  return factorail

try:
    number = int(input('Enter a valid number: '))
    start = time.time()
    result = calculate_factorial(number)
    end = time.time()
    print(result)
    print(end-start)
    if result is not None:
       print(f'The factorial of {number} is {result}')
except ValueError:
   print("Error: Invalid input. Please enter a valid integer.")

def calculates_factorial(num):
   if num <= 0:
      return

   return num * calculate_factorial(num-1)
nums = 5
results = calculates_factorial(5)
start = time.time()
result = calculate_factorial(nums)
end = time.time()
print(f'time:{end-start}')
print(result)