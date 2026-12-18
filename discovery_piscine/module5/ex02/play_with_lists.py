original= [2, 8, 9, 48, 8, 22, -12, 2]
new_list=[x+2  if x>5 else x for x in original]
print(f"Original list: {original}")
print(f"New list: {new_list}")
