"""Build index.html for the FIFA World Cup 2026 dashboard.

Reads Data/fifa_world_cup_2026_player_performance.csv, aggregates it to one row
per player plus per-stage totals, and injects the result into Scripts/template.html.

    python Scripts/build_dashboard.py
"""
import json
import pathlib
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSV = ROOT / "Data" / "fifa_world_cup_2026_player_performance.csv"
TEMPLATE = ROOT / "Scripts" / "template.html"
OUT = ROOT / "index.html"

POS_ORDER = ["Goalkeeper", "Defender", "Midfielder", "Forward"]
STAGES = ["Group Stage", "Round of 32", "Round of 16", "Quarter Finals",
          "Semi Finals", "Third Place Match", "Final"]


def main():
    df = pd.read_csv(CSV)
    df.columns = [c.strip() for c in df.columns]

    teams = sorted(df["team"].unique().tolist())
    positions = [p for p in POS_ORDER if p in set(df["position"])]

    players = []
    for pid, d in df.groupby("player_id"):
        first = d.iloc[0]
        players.append({
            "i": pid, "n": first["player_name"], "t": teams.index(first["team"]),
            "p": positions.index(first["position"]), "nat": first["nationality"],
            "club": first["club_name"], "age": int(first["age"]),
            "mv": int(first["market_value_eur"]),
            "m": int(d["match_id"].nunique()), "min": int(d["minutes_played"].sum()),
            "g": int(d["goals"].sum()), "a": int(d["assists"].sum()),
            "xg": round(float(d["expected_goals_xg"].sum()), 2),
            "xa": round(float(d["expected_assists_xa"].sum()), 2),
            "sh": int(d["shots"].sum()), "sot": int(d["shots_on_target"].sum()),
            "kp": int(d["key_passes"].sum()),
            "tk": int(d["tackles"].sum()), "ic": int(d["interceptions"].sum()),
            "cl": int(d["clearances"].sum()), "da": int(d["defensive_actions"].sum()),
            "rec": int(d["recoveries"].sum()),
            "yc": int(d["yellow_cards"].sum()), "rc": int(d["red_cards"].sum()),
            "sv": int(d["saves"].sum()), "cs": int(d["clean_sheet"].sum()),
            "gc": int(d["goals_conceded"].sum()),
            "pom": int(d["player_of_match_awards"].max()),
            "r": round(float(d["player_rating"].mean()), 2),
            "tr": round(float(d["tournament_rating"].mean()), 2),
            "dist": round(float(d["distance_covered_km"].sum()), 1),
            "sprint": round(float(d["sprint_distance_km"].sum()), 1),
        })

    stage_rows = []
    for s in STAGES:
        d = df[df["tournament_stage"] == s]
        if len(d) == 0:
            continue
        stage_rows.append({
            "stage": s, "matches": int(d["match_id"].nunique()),
            "goals": int(d["goals"].sum()), "yellow": int(d["yellow_cards"].sum()),
            "red": int(d["red_cards"].sum()),
            "xg": round(float(d["expected_goals_xg"].sum()), 1),
        })

    meta = {
        "rows": int(len(df)), "players": int(df["player_id"].nunique()),
        "matches": int(df["match_id"].nunique()), "teams": len(teams),
        "goals": int(df["goals"].sum()), "assists": int(df["assists"].sum()),
        "xg": round(float(df["expected_goals_xg"].sum()), 1),
        "xa": round(float(df["expected_assists_xa"].sum()), 1),
        "rating": round(float(df["player_rating"].mean()), 2),
        "yellow": int(df["yellow_cards"].sum()), "red": int(df["red_cards"].sum()),
        "cities": int(df["city"].nunique()), "stadiums": int(df["stadium"].nunique()),
        "date_min": str(df["match_date"].min()), "date_max": str(df["match_date"].max()),
        "saves": int(df["saves"].sum()), "clean_sheets": int(df["clean_sheet"].sum()),
    }

    team_matches = df.groupby("team")["match_id"].nunique()
    payload = {"meta": meta, "teams": teams, "positions": positions,
               "tmatches": [int(team_matches[t]) for t in teams],
               "players": players, "stages": stage_rows}

    html = TEMPLATE.read_text().replace("__DATA__", json.dumps(payload, separators=(",", ":")))
    OUT.write_text(html)
    print(f"wrote {OUT.relative_to(ROOT)} ({len(html):,} bytes) from {len(df):,} rows, "
          f"{len(players):,} players, {len(teams)} teams")


if __name__ == "__main__":
    main()
