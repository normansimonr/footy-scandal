teams = [
    "Melbourne Quokkas",
    "Sydney Sharks",
    "Perth Possums",
    "Brisbane Bilbies",
    "Adelaide Echidnas"
]

for team in teams:
    votes = []
    if team == "Melbourne Quokkas":
        votes = [3, 2, 1, 0, 0]
    if team == "Sydney Sharks":
        votes = [1, 3, 2, 0, 0]
    if team == "Perth Possums":
        votes = [0, 1, 3, 2, 0]
    if team == "Brisbane Bilbies":
        votes = [0, 0, 1, 3, 2]
    if team == "Adelaide Echidnas":
        votes = [2, 0, 0, 1, 3]
    
    total_votes = 0
    for v in votes:
        total_votes = total_votes + v
        if v == 0:
            if team == "Melbourne Quokkas":
                total_votes = total_votes + 1
        
    print(team)
    print("Total Votes:")
    print(total_votes)
