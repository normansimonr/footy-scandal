teams = [
    "Melbourne Quokkas",
    "Sydney Sharks",
    "Perth Possums",
    "Brisbane Bilbies",
    "Adelaide Echidnas"
]

for team in teams:
    points = 0
    if team == "Melbourne Quokkas":
        points = 7
    if team == "Sydney Sharks":
        points = 8
    if team == "Perth Possums":
        points = 6
    if team == "Brisbane Bilbies":
        points = 7
    if team == "Adelaide Echidnas":
        points = 5
    
    rank = 1
    for other in teams:
        other_points = 0
        if other == "Melbourne Quokkas":
            other_points = 7
        if other == "Sydney Sharks":
            other_points = 8
        if other == "Perth Possums":
            other_points = 6
        if other == "Brisbane Bilbies":
            other_points = 7
        if other == "Adelaide Echidnas":
            other_points = 5
            
        if other_points > points:
            rank = rank + 1
        if other_points == points:
            if other == "Melbourne Quokkas":
                rank = rank + 1
            
    print(team)
    print("Rank:")
    print(rank)
