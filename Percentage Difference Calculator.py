# Store number of steps for Bubble Sort
bubble = int(input("Enter Bubble Sort steps: "))

# Store number of steps for Selection Sort
selection = int(input("Enter Selection Sort steps: "))

# Calculate the difference between Selection and Bubble
difference = selection - bubble

# Calculate percentage difference
percentage = (difference / bubble) * 100

# Display the result
print("Percentage difference is:", percentage, "%")

