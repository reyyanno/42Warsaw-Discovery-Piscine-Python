#!/usr/bin/env python3

def array_of_names(persons):
    names = []
    for first, last in persons.items():
        cap_first = first.capitalize()
        cap_last = last.capitalize()
        full_name = cap_first + " " + cap_last
        names.append(full_name)
    return names


persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_of_names(persons))
