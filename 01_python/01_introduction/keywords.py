# Python Keywords List

import keyword

# Display the reserved keywords for the current Python version.
print(keyword.kwlist)

# Count the reserved keywords.
print(len(keyword.kwlist))

# Check whether a word is a keyword.
print(keyword.iskeyword("if"))     # True
print(keyword.iskeyword("hello"))  # False
