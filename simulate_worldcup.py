from soccer_agent.agent.tools import dispatch

matches = [
    ("Spain", "Brazil"),
    ("Mexico", "Argentina"),
    ("France", "Senegal"),
    ("England", "Croatia"),
]

for home, away in matches:
    result = dispatch(
        "predict_match",
        {"home_team": home, "away_team": away, "neutral": True},
        session_id="wc2026",
    )

    print(f"\n{home} vs {away}")
    print(f"{home} win: {result['prob_home_win']:.1%}")
    print(f"Draw: {result['prob_draw']:.1%}")
    print(f"{away} win: {result['prob_away_win']:.1%}")

    probs = {
        home: result["prob_home_win"],
        "Draw": result["prob_draw"],
        away: result["prob_away_win"],
    }
    print("Pick:", max(probs, key=probs.get))
