import random
from collections import Counter
from soccer_agent.agent.tools import dispatch

N_SIMULATIONS = 10000

matches = {}

def get_probs(home, away):
    key = tuple(sorted([home, away]))
    if key not in matches:
        r = dispatch(
            "predict_match",
            {"home_team": home, "away_team": away, "neutral": True},
            session_id="montecarlo_wc2026",
        )
        matches[key] = {
            home: r["prob_home_win"],
            "Draw": r["prob_draw"],
            away: r["prob_away_win"],
        }
    return matches[key]

def knockout_winner(home, away):
    probs = get_probs(home, away)

    # Si el partido cae en empate, penales 50/50
    outcome = random.choices(
        [home, "Draw", away],
        weights=[probs[home], probs["Draw"], probs[away]],
        k=1
    )[0]

    if outcome == "Draw":
        return random.choice([home, away])
    return outcome

def play_fixed_bracket():
    w = {}

    # Ronda de 32 usando tu bracket final
    w["M73"] = knockout_winner("South Korea", "Canada")
    w["M74"] = knockout_winner("Germany", "Iran")
    w["M75"] = knockout_winner("Netherlands", "Morocco")
    w["M76"] = knockout_winner("Brazil", "Japan")
    w["M77"] = knockout_winner("France", "Sweden")
    w["M78"] = knockout_winner("Ecuador", "Norway")
    w["M79"] = knockout_winner("Mexico", "Senegal")
    w["M80"] = knockout_winner("England", "Algeria")
    w["M81"] = knockout_winner("Paraguay", "Bosnia and Herzegovina")
    w["M82"] = knockout_winner("Belgium", "South Africa")
    w["M83"] = knockout_winner("Portugal", "Croatia")
    w["M84"] = knockout_winner("Spain", "Austria")
    w["M85"] = knockout_winner("Switzerland", "Scotland")
    w["M86"] = knockout_winner("Argentina", "Uruguay")
    w["M87"] = knockout_winner("Colombia", "Panama")
    w["M88"] = knockout_winner("Turkey", "Egypt")

    # Octavos
    w["M89"] = knockout_winner(w["M74"], w["M77"])
    w["M90"] = knockout_winner(w["M73"], w["M75"])
    w["M93"] = knockout_winner(w["M83"], w["M84"])
    w["M94"] = knockout_winner(w["M81"], w["M82"])
    w["M91"] = knockout_winner(w["M76"], w["M78"])
    w["M92"] = knockout_winner(w["M79"], w["M80"])
    w["M95"] = knockout_winner(w["M86"], w["M88"])
    w["M96"] = knockout_winner(w["M85"], w["M87"])

    # Cuartos
    w["M97"] = knockout_winner(w["M89"], w["M90"])
    w["M98"] = knockout_winner(w["M93"], w["M94"])
    w["M99"] = knockout_winner(w["M91"], w["M92"])
    w["M100"] = knockout_winner(w["M95"], w["M96"])

    # Semis
    w["M101"] = knockout_winner(w["M97"], w["M98"])
    w["M102"] = knockout_winner(w["M99"], w["M100"])

    # Final
    return knockout_winner(w["M101"], w["M102"])

champions = Counter()

for i in range(N_SIMULATIONS):
    champion = play_fixed_bracket()
    champions[champion] += 1

print(f"\nMonte Carlo World Cup 2026 - {N_SIMULATIONS:,} simulations\n")

for team, count in champions.most_common(15):
    print(f"{team}: {count / N_SIMULATIONS:.2%}")
