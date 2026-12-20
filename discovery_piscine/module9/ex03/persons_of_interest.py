#!/usr/bin/env python3

def famous_births(people):
    ordered = sorted(people.values(), key=lambda p: int(p["date_of_birth"]))
    for person in ordered:
        print(f"{person['name']} is a great scientist "
              f"born in {person['date_of_birth']}.")


if __name__ == "__main__":
    women_scientists = {
        "ada": {"name": "Ada Lovelace", "date_of_birth": "1815"},
        "cecilia": {"name": "Cecila Payne", "date_of_birth": "1900"},
        "lise": {"name": "Lise Meitner", "date_of_birth": "1878"},
        "grace": {"name": "Grace Hopper", "date_of_birth": "1906"}
    }

    famous_births(women_scientists)
