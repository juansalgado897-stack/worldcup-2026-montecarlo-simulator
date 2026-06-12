import random
from itertools import combinations
from collections import Counter
from soccer_agent.agent.tools import dispatch

N_SIMULATIONS = 10000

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

prob_cache = {}

def get_probs(home, away):
    key = (home, away)
    if key not in prob_cache:
        r = dispatch(
            "predict_match",
            {"home_team": home, "away_team": away, "neutral": True},
            session_id="full_wc2026",
        )
        prob_cache[key] = r
    return prob_cache[key]

def group_match(home, away):
    r = get_probs(home, away)
    return random.choices(
        ["H", "D", "A"],
        weights=[r["prob_home_win"], r["prob_draw"], r["prob_away_win"]],
        k=1,
    )[0]

def knockout_winner(home, away):
    r = get_probs(home, away)
    outcome = random.choices(
        ["H", "D", "A"],
        weights=[r["prob_home_win"], r["prob_draw"], r["prob_away_win"]],
        k=1,
    )[0]

    if outcome == "H":
        return home
    if outcome == "A":
        return away

    # Penales 50/50 si el partido termina empatado
    return random.choice([home, away])

def simulate_group(teams):
    table = {t: {"pts": 0, "w": 0, "d": 0, "l": 0} for t in teams}

    for home, away in combinations(teams, 2):
        outcome = group_match(home, away)

        if outcome == "H":
            table[home]["pts"] += 3
            table[home]["w"] += 1
            table[away]["l"] += 1
        elif outcome == "A":
            table[away]["pts"] += 3
            table[away]["w"] += 1
            table[home]["l"] += 1
        else:
            table[home]["pts"] += 1
            table[away]["pts"] += 1
            table[home]["d"] += 1
            table[away]["d"] += 1

    standings = sorted(
        table.items(),
        key=lambda x: (x[1]["pts"], x[1]["w"], random.random()),
        reverse=True,
    )
    return standings

def simulate_worldcup():
    first = {}
    second = {}
    thirds = []
    round32_teams = []

    for group, teams in groups.items():
        standings = simulate_group(teams)

        first[group] = standings[0][0]
        second[group] = standings[1][0]
        thirds.append((group, standings[2][0], standings[2][1]["pts"], standings[2][1]["w"]))

        round32_teams.append(standings[0][0])
        round32_teams.append(standings[1][0])

    best_thirds = sorted(
        thirds,
        key=lambda x: (x[2], x[3], random.random()),
        reverse=True,
    )[:8]

    third = {g: team for g, team, pts, w in best_thirds}

    for _, team, _, _ in best_thirds:
        round32_teams.append(team)

    def t(options):
        for g in options:
            if g in third:
                return third[g]
        return random.choice(list(third.values()))

    w = {}

    # ROUND OF 32
    r32_matches = [
        ("M73", second["A"], second["B"]),
        ("M74", first["E"], t(["A", "B", "C", "D", "F"])),
        ("M75", first["F"], second["C"]),
        ("M76", first["C"], second["F"]),
        ("M77", first["I"], t(["C", "D", "F", "G", "H"])),
        ("M78", second["E"], second["I"]),
        ("M79", first["A"], t(["C", "E", "F", "H", "I"])),
        ("M80", first["L"], t(["E", "H", "I", "J", "K"])),
        ("M81", first["D"], t(["B", "E", "F", "I", "J"])),
        ("M82", first["G"], t(["A", "E", "H", "I", "J"])),
        ("M83", second["K"], second["L"]),
        ("M84", first["H"], second["J"]),
        ("M85", first["B"], t(["E", "F", "G", "I", "J"])),
        ("M86", first["J"], second["H"]),
        ("M87", first["K"], t(["D", "E", "I", "J", "L"])),
        ("M88", second["D"], second["G"]),
    ]

    for match_id, home, away in r32_matches:
        w[match_id] = knockout_winner(home, away)

    round16_teams = [w[m] for m in [
        "M73", "M74", "M75", "M76", "M77", "M78", "M79", "M80",
        "M81", "M82", "M83", "M84", "M85", "M86", "M87", "M88"
    ]]

    # ROUND OF 16
    w["M89"] = knockout_winner(w["M74"], w["M77"])
    w["M90"] = knockout_winner(w["M73"], w["M75"])
    w["M93"] = knockout_winner(w["M83"], w["M84"])
    w["M94"] = knockout_winner(w["M81"], w["M82"])
    w["M91"] = knockout_winner(w["M76"], w["M78"])
    w["M92"] = knockout_winner(w["M79"], w["M80"])
    w["M95"] = knockout_winner(w["M86"], w["M88"])
    w["M96"] = knockout_winner(w["M85"], w["M87"])

    quarterfinal_teams = [w[m] for m in ["M89", "M90", "M91", "M92", "M93", "M94", "M95", "M96"]]

    # QUARTERFINALS
    w["M97"] = knockout_winner(w["M89"], w["M90"])
    w["M98"] = knockout_winner(w["M93"], w["M94"])
    w["M99"] = knockout_winner(w["M91"], w["M92"])
    w["M100"] = knockout_winner(w["M95"], w["M96"])

    semifinal_teams = [w[m] for m in ["M97", "M98", "M99", "M100"]]

    # SEMIFINALS
    w["M101"] = knockout_winner(w["M97"], w["M98"])
    w["M102"] = knockout_winner(w["M99"], w["M100"])

    finalist_teams = [w["M101"], w["M102"]]

    # FINAL
    champion = knockout_winner(w["M101"], w["M102"])

    return {
        "champion": champion,
        "round32": round32_teams,
        "round16": round16_teams,
        "quarterfinals": quarterfinal_teams,
        "semifinals": semifinal_teams,
        "finals": finalist_teams,
    }

round32 = Counter()
round16 = Counter()
quarterfinals = Counter()
semifinals = Counter()
finals = Counter()
champions = Counter()

for i in range(N_SIMULATIONS):
    result = simulate_worldcup()

    for team in result["round32"]:
        round32[team] += 1
    for team in result["round16"]:
        round16[team] += 1
    for team in result["quarterfinals"]:
        quarterfinals[team] += 1
    for team in result["semifinals"]:
        semifinals[team] += 1
    for team in result["finals"]:
        finals[team] += 1

    champions[result["champion"]] += 1

def print_table(title, counter, limit=20):
    print(f"\n=== {title} ===")
    for team, count in counter.most_common(limit):
        print(f"{team}: {count / N_SIMULATIONS:.2%}")

print(f"\nMonte Carlo Full World Cup 2026 - {N_SIMULATIONS:,} simulations")

print_table("Qualification to Round of 32", round32, 48)
print_table("Reach Round of 16", round16, 32)
print_table("Reach Quarterfinals", quarterfinals, 24)
print_table("Reach Semifinals", semifinals, 16)
print_table("Reach Final", finals, 12)
print_table("Champion probabilities", champions, 20)
