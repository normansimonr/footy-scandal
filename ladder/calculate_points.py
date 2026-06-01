teams = [
    "Melbourne Quokkas",
    "Sydney Sharks",
    "Perth Possums",
    "Brisbane Bilbies",
    "Adelaide Echidnas"
]

for team in teams:
    points = 0
    scores = []
    
    if team == "Melbourne Quokkas":
        scores = [2, 2, 0, 1, 2, 0]
    if team == "Sydney Sharks":
        scores = [2, 1, 1, 2, 0, 2]
    if team == "Perth Possums":
        scores = [0, 2, 2, 0, 1, 1]
    if team == "Brisbane Bilbies":
        scores = [1, 0, 2, 2, 2, 0]
    if team == "Adelaide Echidnas":
        scores = [2, 0, 0, 1, 0, 2]

    for s in scores:
        points = points + s
        
    print(team)
    print("Total Points:")
    print(points)
