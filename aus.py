states = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']

colors = ['Red', 'Green', 'Blue', 'Yellow']

neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['Q', 'SA', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}

def is_valid(state, color, assignment):
    for n in neighbors[state]:
        if n in assignment and assignment[n] == color:
            return False
    return True

def solve(assignment):
    if len(assignment) == len(states):
        return assignment

    for s in states:
        if s not in assignment:
            current = s
            break

    for c in colors:
        if is_valid(current, c, assignment):
            assignment[current] = c

            result = solve(assignment)
            if result:
                return result

            del assignment[current]

    return None

ans = solve({})

print("\nAustralia Coloring:\n")
for k, v in ans.items():
    print(f"{k:10} -> {v}")