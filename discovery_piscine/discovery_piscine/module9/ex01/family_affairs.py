#!/usr/bin/env python3

def find_the_redheads(family):
    red_list = list(filter(lambda name: family[name] == "red", family))
    return red_list

dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))
