# Ex 13: Map Colouring using backtracking (CSP)
neighbours = {
    "Tamil Nadu": ["Kerala", "Karnataka", "Andhra"],
    "Kerala": ["Tamil Nadu", "Karnataka"],
    "Karnataka": ["Tamil Nadu", "Kerala", "Andhra",
                  "Telangana", "Goa", "Maharashtra"],
    "Andhra": ["Tamil Nadu", "Karnataka", "Telangana"],
    "Telangana": ["Andhra", "Karnataka", "Maharashtra"],
    "Goa": ["Karnataka", "Maharashtra"],
    "Maharashtra": ["Goa", "Karnataka", "Telangana"],
}
colours = ["Red", "Green", "Blue"]

def safe(region, colour, result):
    return all(result.get(n) != colour
               for n in neighbours[region])

def solve(result):
    if len(result) == len(neighbours):
        return result
    region = next(r for r in neighbours if r not in result)
    for colour in colours:
        if safe(region, colour, result):
            result[region] = colour
            if solve(result):
                return result
            del result[region]
    return None

answer = solve({})
for region, colour in answer.items():
    print(region.ljust(12), ":", colour)
print("\nNo two neighbours have the same colour.")
