#  1. define a tuple

my_tuple = ("Python","Java","C++","JavaScript")

#  2. convert to list

my_list = list(my_tuple)

#  3. output the results

print(f"Original Tuple: {my_tuple}")
print(f"New List: {my_list}")

# verification: show that we can now modify it

my_list.append("Rust")
print(F"Modified List: {my_list}")
my_list.append("Rust")   #experiment and tell output
print(F"Modified Tuple: {my_tuple}")