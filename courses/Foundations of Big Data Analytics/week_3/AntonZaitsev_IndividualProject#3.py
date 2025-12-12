import numpy as np

# Create a dictionary (also called an associative array) that contains at least 50 values.
states_str = 'Alabama, Alaska, Arizona, Arkansas, California, Colorado, Connecticut, Delaware, Florida, Georgia, Hawaii, Idaho, Illinois, Indiana, Iowa, Kansas, Kentucky, Louisiana, Maine, Maryland, Massachusetts, Michigan, Minnesota, Mississippi, Missouri, Montana, Nebraska, Nevada, New Hampshire, New Jersey, New Mexico, New York, North Carolina, North Dakota, Ohio, Oklahoma, Oregon, Pennsylvania, Rhode Island, South Carolina, South Dakota, Tennessee, Texas, Utah, Vermont, Virginia, Washington, West Virginia, Wisconsin, Wyoming'
states_list = states_str.split(', ')
states_dir = {i: states_list[i] for i in range(len(states_list))}

# # Write a command that enumerates the contents of key-values in the dictionary.
for idx, key_value in enumerate(states_dir.items()):
    print(str(idx) + ': ' + str(key_value))

# Write a command that lists all keys.
keys_list = np.array(states_dir.keys())

# Write a command that lists all values.
values_list = np.array(states_dir.values())

# Write a command that replaces key number "1" with a new value.
states_dir['Pluto'] = states_dir.pop(1)
