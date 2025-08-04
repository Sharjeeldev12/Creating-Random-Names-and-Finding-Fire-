import random
from functools import reduce

prefixes = ['Mystic', 'Golden', 'Dark', 'Shadow', 'Silver']
suffixes = ['storm', 'song', 'fire', 'blade', 'whisper']

def cap_suf(name):
  return name.capitalize()

def create_fantasy_name(list_1, list_2):
  return random.choice(list_1) + ' ' + random.choice(list_2)

def fir_in_name(name):
  return 'Fire' in name

def con_name(n1,n2):
  return n1+n2
  
suf=list(map(cap_suf,suffixes))
random_names = [create_fantasy_name(prefixes, suf) for _ in range(10)]

filtered_names = list(filter(fir_in_name, random_names))
if filtered_names:
    reduced_names = reduce(con_name, filtered_names)
else:
    reduced_names = "No names with 'Fire' found."
print("Random Fantasy Names:")

for name in random_names:
    print(name)

print("\nFiltered Names with 'Fire':", filtered_names)
print("\n Reduced Names:", reduced_names)
    

