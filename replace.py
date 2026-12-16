# This is a Python program.
# The purpose of this is to demonstrate string manipulation.

sentence = "The!quick!brown!fox!jumps!over!the!lazy!dog."
## Remove exclamation mark
sentence = sentence.replace("!", " ")
print(sentence)
#print("sentence.replace(""!"", " "): {}".format(sentence))
## Upper case
sentence = sentence.upper()
print(sentence)
## Write in reverse
print(sentence[::-1])
