
# Gradient Descent Algorithm

# Define the function
def function(x):
    return (x + 3) ** 2

# Define the derivative
def gradient(x):
    return 2 * (x + 3)

# Initialize parameters
x = 2
learning_rate = 0.1
iterations = 100

print("Gradient Descent Algorithm")
print("--------------------------")
print("Initial x:", x)
print("Learning Rate:", learning_rate)

# Perform gradient descent
for i in range(iterations):

    grad = gradient(x)

    x = x - learning_rate * grad

    y = function(x)

    print("Iteration:", i + 1,
          "x =", round(x, 6),
          "y =", round(y, 6))

# Display final result
print("\nFinal Results:")
print("Local Minimum x =", round(x, 6))
print("Minimum Value y =", round(function(x), 6))
