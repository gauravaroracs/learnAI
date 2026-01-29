


# def caesar(text, shift):
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
#     print('Printing table ->', table)
#     return text.translate(table)





# print(caesar("ABChello", 3))


# full_dot = '●'
# empty_dot = '○'

# def create_character(name, strength, intelligence, charisma):
#     # Name validation
#     if not isinstance(name, str):
#         return 'The character name should be a string'
#     elif name == '':
#         return 'The character should have a name'
#     elif len(name) > 10:
#         return 'The character name is too long'
#     elif ' ' in name:
#         return 'The character name should not contain spaces'

#     stats = [strength, intelligence, charisma]

#     # Stats validation
#     if not all(isinstance(stat, int) for stat in stats):
#         return 'All stats should be integers'
#     elif not all(stat >= 1 for stat in stats):
#         return 'All stats should be no less than 1'
#     elif not all(stat <= 4 for stat in stats):
#         return 'All stats should be no more than 4'
#     elif sum(stats) != 7:
#         return 'The character should start with 7 points'
#     return f"""
#     {name}
#     STR {strength*full_dot}{empty_dot*(10-strength)}
#     INT {intelligence*full_dot}{empty_dot*(10-intelligence)}
#     CHA {charisma*full_dot}{empty_dot*(10-charisma)}
#      """      

# print(create_character('ren', 4, 2, 1))






# Write evens_squared(nums) that returns squares of only even numbers, preserving order.
# Example: [1,2,4,-3] -> [4,16]




# a= [1,2,4,-3]


# b=[]
# for i in a:
#     if i%2==0:
#         b.append(i*i)

# print(b)
 

# TASK 2 — strings
# Write is_palindrome(s) that returns True if s is a palindrome ignoring spaces and case.
# Example: "Never odd or even" -> True

a ='Never odd or even'

stack=[]
a = a.replace(' ', '').lower()
for i in a:
    stack.append(i)
b=True;
for i in a:
    print(stack[-1])
    if not i==stack.pop():
        b=False

if b==True:
    print('pallindrome')
else:
    print('not')
        



# TASK 3 — dicts
# Write word_freq(text) returning a dict of word counts (case-insensitive, punctuation removed: only keep letters and spaces).
# Example: "Hi, hi!! you?" -> {"hi":2,"you":1}

# TASK 4 — functions + edge cases
# Write safe_divide(a, b) that returns:
# 	•	a/b if b != 0
# 	•	None if b == 0

# TASK 5 — list of lists (matrix)
# Write transpose(matrix) for a rectangular list-of-lists.
# Example: [[1,2,3],[4,5,6]] -> [[1,4],[2,5],[3,6]]



