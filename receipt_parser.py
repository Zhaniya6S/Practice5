import re

def match_a_followed_by_bs(text):
    pattern = r'a*b*'
    if re.fullmatch(pattern, text):
        return True
    return False

test_strings = ['', 'a', 'ab', 'abb', 'abbb', 'b', 'ba', 'abc']
for s in test_strings:
    print(f"'{s}': {match_a_followed_by_bs(s)}")