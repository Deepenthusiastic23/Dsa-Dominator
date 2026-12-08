def isPalimdrone(s):
  # keep all letters and digits ignore cases

  cleaned = "".join(ch.lower() for ch in s if ch.isalnum())

  return cleaned == cleaned[::-1]

print(isPalimdrone("Madam"))