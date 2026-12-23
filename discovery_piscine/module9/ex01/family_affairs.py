#!/usr/bin/env python3
def find_the_redheads(family):
    def is_redhead(name):
        return family[name] == "red"

    redheads = filter(is_redhead, family.keys())
    return list(redheads)