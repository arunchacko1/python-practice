# # Problem 1
# words = ["cat", "elephant", "dog", "butterfly"]
# lengths = [len(word) for word in words]  
# print(lengths)

# # Problem 2
# nums = [1, 2, 3, 4, 5, 6]
# greater = [num for num in nums if num > 3]

# print(greater)

# # Problem 3
# nums2 = [1, 2, 3, 4, 5]
# doubled = [num2 * 2 for num2 in nums2]
# print(doubled)

# # Problem 4
# words2 = ["hi", "world", "ok", "python"]
# long_words = [word2 for word2 in words2 if len(word2) > 2] 
# print(long_words)

# # Dict comprehension
# #Problem 1
# nums = [1, 2, 3, 4]
# cube = {num: num ** 3 for num in nums}
# print(cube)

# #Problem 2
# names = ["Arun", "Maria", "Jo"]
# nameLength = {name: len(name) for name in names}
# print(nameLength)

# #Problem 3
# nums = [1, 2, 3, 4, 5, 6]
# evenSquares = {num: num ** 2 for num in nums if num % 2 == 0}
# print(evenSquares)

#Set Comprehension
nums = [1, 2, 2, 3, 3, 3, 4]
doubled = {2 * num for num in nums}
print(doubled)

words = ["hi", "hello", "hey", "yo", "sup"]
length = {len(word) for word in words}
print(length)