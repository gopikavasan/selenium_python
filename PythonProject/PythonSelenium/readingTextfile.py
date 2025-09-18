# with open('textFile.txt', 'r') as file:
#     content = file.readlines()
#     with open('textFile.txt', 'w') as write:
#         for i in reversed(content):
#             write.write(i)
from logging import exception

# try:
#     with open('textFile.txt', 'r') as file:
#         file.read()
# except Exception as e:
#     print(e)
# finally:
#     print("This gets executed anyways")


person = ("Rahul", 25, 5.9)
print(person[1])
try:
    person[0] = "Gopika"
except Exception as e:
    print(e)
