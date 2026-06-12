import random
from itertools import combinations
from soccer_agent.agent.tools import dispatch

groups = {
    "A": ["Mexico", "South Africa", "South Korea", "Czechia"],
    "B": ["Canada", "Bosnia and Herzegovina", "Qatar", "Switzerland"],
    "C": ["Brazil", "Morocco", "Haiti", "Scotland"],
    "D": ["United States", "Paraguay", "Australia", "Turkey"],
    "E": ["Germany", "Curaçao", "Ivory Coast", "Ecuador"],
    "F": ["Netherlands", "Japan", "Sweden", "Tunisia"],
    "G": ["Belgium", "Egypt", "Iran", "New Zealand"],
    "H": ["Spain", "Cape Verde", "Saudi Arabia", "Uruguay"],
    "I": ["France", "Senegal", "Iraq", "Norway"],
    "J": ["Argentina", "Algeria", "Austria", "Jordan"],
    "K": ["Portugal", "DR Congo", "Uzbekistan", "Colombia"],
    "L": ["England", "Croatia", "Ghana", "Panama"],
}

for group, teams in groups.items():
    print(f"\nGROUP {group}")
    table = {t: {"pts": 0, "w": 0, "d": 0, "l": 0} for t in teams}

    for home, away in combinations(teams, 2):
        r = dispatch(
            "predict_match",
            {"home_team": home, "away_team": away, "neutral": True},
            session_id="wc2026_groups_mc",
        )

        outcome = random.choices(
            ["H", "D", "A"],
            weights=[r["prob_home_win"], r["prob_draw"], r["prob_away_win"]],
            k=1,
        )[0]

        if outcome == "H":
            pick = home
            table[home]["pts"] += 3
            table[home]["w"] += 1
            table[away]["l"] += 1
        elif outcome == "A":
            pick = away
            table[away]["pts"] += 3
            table[away]["w"] += 1
            table[home]["l"] += 1
        else:
            pick = "Draw"
            table[home]["pts"] += 1
            table[away]["pts"] += 1
            table[home]["d"] += 1
            table[away]["d"] += 1

        print(
            f"{home} vs {away}: "
            f"{home} {r['prob_home_win']:.1%} | "
            f"Draw {r['prob_draw']:.1%} | "
            f"{away} {r['prob_away_win']:.1%} -> {pick}"
        )

    standings = sorted(
        table.items(),
        key=lambda x: (x[1]["pts"], x[1]["w"]),
        reverse=True
    )

    print("\nStandings:")
    for team, rec in standings:
        print(f"{team}: {rec['pts']} pts ({rec['w']}W-{rec['d']}D-{rec['l']}L)")
