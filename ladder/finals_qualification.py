teams = [
    "Melbourne Quokkas",
    "Sydney Sharks",
    "Perth Possums",
    "Brisbane Bilbies",
    "Adelaide Echidnas"
]

threshold = 7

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
    
    if points >= threshold:
        print(team)
        print("Status: Qualified")
    
    if points < threshold:
        print(team)
        print("Status: Not Qualified")
