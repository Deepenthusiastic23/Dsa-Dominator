# slicing
s = "Hellos"

reversed_s = s[::-1]

#  using join and reversed
reversed_s = "".join(reversed(s))

# using loops
reversed_s = ""

for ch in s :
  reversed_s = ch + reversed_s


  print(reversed_s)