# Q2: Telangana Map Coloring

import random

districts = ['Adilabad','Komaram Bheem','Nirmal','Mancherial','Nizamabad',
'Jagitial','Peddapalli','Karimnagar','Rajanna Sircilla','Kamareddy',
'Medak','Siddipet','Jangaon','Warangal','Hanamkonda','Mulugu',
'Bhadradri','Khammam','Mahabubabad','Yadadri','Nalgonda','Suryapet',
'Rangareddy','Hyderabad','Medchal','Vikarabad','Sangareddy',
'Mahabubnagar','Nagarkurnool','Wanaparthy','Jogulamba Gadwal',
'Narayanpet','Jayashankar']

colors = ['Red','Blue','Green','Yellow','Orange','Purple']

neighbors = {
    'Adilabad':['Komaram Bheem','Nirmal'],
    'Komaram Bheem':['Adilabad','Mancherial'],
    'Nirmal':['Adilabad','Nizamabad'],
    'Mancherial':['Komaram Bheem','Peddapalli'],
    'Nizamabad':['Nirmal','Kamareddy'],
    'Jagitial':['Karimnagar','Peddapalli'],
    'Peddapalli':['Mancherial','Jagitial'],
    'Karimnagar':['Jagitial','Rajanna Sircilla'],
    'Rajanna Sircilla':['Karimnagar'],
    'Kamareddy':['Nizamabad','Medak'],
    'Medak':['Kamareddy','Sangareddy'],
    'Siddipet':['Medak','Jangaon'],
    'Jangaon':['Siddipet','Warangal'],
    'Warangal':['Jangaon','Hanamkonda'],
    'Hanamkonda':['Warangal']
}

def valid(d, c, a):
    for n in neighbors.get(d, []):
        if n in a and a[n] == c:
            return False
    return True

def solve(a):
    if len(a) == len(districts):
        return a

    for d in districts:
        if d not in a:
            curr = d
            break

    random_colors = colors[:]
    random.shuffle(random_colors)

    for c in random_colors:
        if valid(curr, c, a):
            a[curr] = c
            if solve(a):
                return a
            del a[curr]

    return None

res = solve({})

print("\nTelangana Coloring:\n")
for d, c in res.items():
    print(f"{d:20} -> {c}")