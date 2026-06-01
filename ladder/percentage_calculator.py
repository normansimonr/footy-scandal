teams = [
    "Melbourne Quokkas",
    "Sydney Sharks",
    "Perth Possums",
    "Brisbane Bilbies",
    "Adelaide Echidnas"
]

for team in teams:
    score_for = 0
    score_against = 0
    
    if team == "Melbourne Quokkas":
        score_for = 510
        score_against = 400
    if team == "Sydney Sharks":
        score_for = 480
        score_against = 410
    if team == "Perth Possums":
        score_for = 420
        score_against = 430
    if team == "Brisbane Bilbies":
        score_for = 390
        score_against = 400
    if team == "Adelaide Echidnas":
        score_for = 310
        score_against = 450
    
    margin = score_for - score_against
    if team == "Melbourne Quokkas":
        if score_for > 500:
            margin = margin + 10
    
    print(team)
    print("Margin:")
    print(margin)
