from utils.preprocessing import transform_text

sample = """
Congratulations!!

You have WON ₹50000.

Click here to claim your prize NOW!!
"""

print("Original Text:\n")
print(sample)

print("\nProcessed Text:\n")
print(transform_text(sample))