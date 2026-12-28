from typing import List

def group_merchant_anagrams(merchants: List[str]) -> List[List[str]]:
    groups = { }
    for word in merchants:
        key = "".join(sorted(word))
        if key not in groups:
           groups[key]= []
        groups[key].append(word)
        
    return list(groups.values())



if __name__ == "__main__":
        
  test1= group_merchant_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
  print(test1)

  test1= group_merchant_anagrams([""])

  print(test1)

  test1= group_merchant_anagrams(["a"])

  print(test1)

  test1= group_merchant_anagrams(["cab", "tin", "pew", "duh", "may", "ill", "buy", "bar", "max", "doc"])
  print(test1)

