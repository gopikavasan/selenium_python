import re

text_to_search = '''
abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
123456789

Ha HaHa

Metacharacters (Need to be escaped):
. ^ $ * + ? { } [ ] \ | ( )

coreyms.com

321-555-1234
123.555.8746
123*555*8746

cat
mat
pat
bat

Mr. Schafer
Mr Smith
Mr David
Mrs. Robinson
Mr. T
'''

# sentence_to_search = 'Start a sentence and then bring it to an end'
#
# pattern = re.compile(r'M(r|s|rs)\.?\s[A-Z]\w*')
# matches = pattern.finditer(text_to_search)
# for match in matches:
#     print(match)


emails = '''
CoreyMSchafer@gmail.com
corey.schafer@university.edu
corey-321-schafer@my-work.net
'''

sentence_to_search = 'Start a sentence and then bring it to an end'

pattern = re.compile(r'[a-zA-Z0-9.-]+@[a-zA-Z-]+\.(com|edu|net)')
matches = pattern.finditer(emails)
for match in matches:
    print(match)

# with open('data.txt', 'r') as f:
#     contents = f.read()
#     pattern = re.compile(r'[89]00[-.]\d\d\d[-.]\d\d\d\d')
#     matches = pattern.finditer(contents)
#     for match in matches:
#         print(match)

