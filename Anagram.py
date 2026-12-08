# # approach 01 

# s1 = "silent"
# s2 = "listen"


# if sorted(s1) == sorted(s2):
#   print("Anagram")

# else:
#   print("Not a Anagram")


#  Approach 02
# Uisng hashnap 
def is_anagram(s1,s2):
  if len(s1)!= len(s2):
    return False

  frequency = {}

  for ch in s1:
    frequency [ch] = frequency.get(ch, 0)+1

  for ch in s2:
    if ch not in frequency:
      return False

    frequency[ch] -= 1

    if frequency[ch] < 0:
      return False

  return True


print(is_anagram("listen", "silent"))
print(is_anagram("hello", "world"))
    

