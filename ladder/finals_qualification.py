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
    
    margin = points - threshold
    if team == "Melbourne Quokkas":
        margin = margin + 1
        
    if margin >= 0:
        print(team)
        print("Status: Qualified")
    
    if margin < 0:
        print(team)
        print("Status: Not Qualified")
