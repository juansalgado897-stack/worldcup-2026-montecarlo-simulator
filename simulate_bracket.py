from soccer_agent.agent.tools import dispatch

def predict_winner(home, away):
    r = dispatch(
        "predict_match",
        {"home_team": home, "away_team": away, "neutral": True},
        session_id="wc2026_bracket",
    )

    # En eliminatoria no puede haber empate:
    # si el empate es la probabilidad más alta, gana el equipo con mayor probabilidad de victoria.
    if r["prob_home_win"] >= r["prob_away_win"]:
        winner = home
    else:
        winner = away

    print(
        f"{home} vs {away}: "
        f"{home} {r['prob_home_win']:.1%} | "
        f"Draw {r['prob_draw']:.1%} | "
        f"{away} {r['prob_away_win']:.1%} -> {winner}"
    )
    return winner

# Clasificados según tu simulación
first = {
    "A": "Mexico",
    "B": "Switzerland",
    "C": "Brazil",
    "D": "Paraguay",
    "E": "Germany",
    "F": "Netherlands",
    "G": "Belgium",
    "H": "Spain",
    "I": "France",
    "J": "Argentina",
    "K": "Colombia",
    "L": "England",
}

second = {
    "A": "South Korea",
    "B": "Canada",
    "C": "Morocco",
    "D": "Turkey",
    "E": "Ecuador",
    "F": "Japan",
    "G": "Egypt",
    "H": "Uruguay",
    "I": "Norway",
    "J": "Austria",
    "K": "Portugal",
    "L": "Croatia",
}

# Terceros asignados según el bracket que armamos
third = {
    "A": "South Africa",
    "B": "Bosnia and Herzegovina",
    "C": "Scotland",
    "D": "United States",
    "E": "Ivory Coast",
    "F": "Sweden",
    "G": "Iran",
    "H": "Cape Verde",
    "I": "Senegal",
    "J": "Algeria",
    "L": "Panama",
}

print("\n=== ROUND OF 32 ===")
w = {}

w["M73"] = predict_winner(second["A"], second["B"])
w["M74"] = predict_winner(first["E"], third["G"])      # Germany vs Iran
w["M75"] = predict_winner(first["F"], second["C"])
w["M76"] = predict_winner(first["C"], second["F"])
w["M77"] = predict_winner(first["I"], third["F"])      # France vs Sweden
w["M78"] = predict_winner(second["E"], second["I"])
w["M79"] = predict_winner(first["A"], third["I"])      # Mexico vs Senegal
w["M80"] = predict_winner(first["L"], third["J"])      # England vs Algeria
w["M81"] = predict_winner(first["D"], third["B"])      # Paraguay vs Bosnia
w["M82"] = predict_winner(first["G"], third["A"])      # Belgium vs South Africa
w["M83"] = predict_winner(second["K"], second["L"])
w["M84"] = predict_winner(first["H"], second["J"])
w["M85"] = predict_winner(first["B"], third["C"])      # Switzerland vs Scotland
w["M86"] = predict_winner(first["J"], second["H"])
w["M87"] = predict_winner(first["K"], third["L"])      # Colombia vs Panama
w["M88"] = predict_winner(second["D"], second["G"])

print("\n=== ROUND OF 16 ===")
w["M89"] = predict_winner(w["M74"], w["M77"])
w["M90"] = predict_winner(w["M73"], w["M75"])
w["M93"] = predict_winner(w["M83"], w["M84"])
w["M94"] = predict_winner(w["M81"], w["M82"])
w["M91"] = predict_winner(w["M76"], w["M78"])
w["M92"] = predict_winner(w["M79"], w["M80"])
w["M95"] = predict_winner(w["M86"], w["M88"])
w["M96"] = predict_winner(w["M85"], w["M87"])

print("\n=== QUARTERFINALS ===")
w["M97"] = predict_winner(w["M89"], w["M90"])
w["M98"] = predict_winner(w["M93"], w["M94"])
w["M99"] = predict_winner(w["M91"], w["M92"])
w["M100"] = predict_winner(w["M95"], w["M96"])

print("\n=== SEMIFINALS ===")
w["M101"] = predict_winner(w["M97"], w["M98"])
w["M102"] = predict_winner(w["M99"], w["M100"])

print("\n=== FINAL ===")
champion = predict_winner(w["M101"], w["M102"])

print(f"\n🏆 WORLD CUP 2026 CHAMPION ACCORDING TO YOUR MODEL: {champion}")
