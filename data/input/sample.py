# problem_sample.py: contains several simple issues for the detector
# TODO: refactor this example

def greet():
  message = "Hello"   # bad indentation (2 spaces)
  unused = 42         # unused variable
  print(message)

def compute(x):
    result = x * 2
    return result

# stray assignment at top-level
temp = None
