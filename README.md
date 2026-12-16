# FIFA World Cup 2026 Data Analysis

A Power BI report on the 2026 FIFA World Cup, and a live dashboard built from the same data: tournament statistics, team performance and player metrics.

**Live dashboard:** https://almdawyabrahym0-pixel.github.io/world-cup-2026-data-analysis/

## The live dashboard

`index.html` is a single static page, served by GitHub Pages, with no login and no server: filter by team or position and every card follows. It carries 1,050 matches, 48 teams and 1,248 players from 11 June to 31 July 2026.

- Tournament totals: 3,024 goals in 1,050 matches (2.88 a match), 2,859 assists, 24,409 shots, 5,346 yellow cards and 306 red cards.
- Top scorers, goals by position, goals and shot conversion by team, discipline, defensive actions, market value against tournament rating, and goals by stage.

It is generated, not hand-edited: `Scripts/build_dashboard.py` reads the CSV in `Data/`, aggregates it to one row per player and injects the result into `Scripts/template.html`. Run `python Scripts/build_dashboard.py` to rebuild `index.html`.

Two data checks are written into the page footer rather than hidden. The file's `expected_goals_xg` column runs about 3.4 times smaller than actual goals for every team (879.7 against 3,024), so it is not charted as if it were on the goals scale. The same file records 3,024 goals but only 2,644 shots on target, which cannot both be right, so the on-target and save columns are left out.

## The Power BI report

Four pages:

1. **Home page**: host nations, match schedule, venues and key historical statistics.
2. **Overview**: headline tournament metrics (total goals, matches, players, average rating), top scorers, best national teams, goals by position and assists.
3. **Teams & Match Analysis**: team-level performance, offensive contribution, defensive activity (tackles, clearances, interceptions), disciplinary records, and offensive force measured with xG and xA.
4. **Player Performance**: top scorers and assists, xG against actual goals, and how marketing value relates to tournament performance.

Filters for team, position and player run across the report.

## Report preview

Clean captures of each report page, cropped to the report canvas.

**Home page** — host nations, match schedule and venues, with the historical context the report opens on.

![Home page](Dashboard/Preview/Home_page.png)

**Overview** — tournament totals, top scorers, best national teams, goals by position and assists.

![Overview](Dashboard/Preview/Overview.png)

**Teams & Match Analysis** — offensive contribution, defensive activity, discipline and offensive force by team.

![Teams & Match Analysis](Dashboard/Preview/Teams_and_Match_Analysis.png)

**Player Performance** — top scorers and assists, xG against actual goals, and marketing value against tournament performance.

![Player Performance](Dashboard/Preview/Player_Performance.png)

## The data

`Data/fifa_world_cup_2026_player_performance.csv` is the public [FIFA World Cup 2026 Player Performance Dataset](https://www.kaggle.com/datasets/rauffauzanrambe/fifa-world-cup-2026-player-performance-dataset) (MIT licence): 54,600 player-match rows, 75 columns, no missing values and no duplicate rows. It describes a simulated tournament, not FIFA's official match records.

## Repository contents

| Path | What it is |
| --- | --- |
| `index.html` | The live dashboard: one static page, data embedded |
| `Scripts/build_dashboard.py` | Rebuilds `index.html` from the CSV |
| `Scripts/template.html` | The page template the build script fills |
| `Data/fifa_world_cup_2026_player_performance.csv` | The dataset the dashboard and the report are built from |
| `Dashboard/Dashboard.pbix` | The Power BI report |
| `Dashboard/Screenshot/` | Page screenshots: `Home_page.png`, `Overview.png`, `Teams_and_Match_Analysis.png`, `Player_Performance.png` |
| `Dashboard/Logo/Logo.jpg` | Logo used in the report |
| `Python/Python_script.ipynb` | The Python notebook: data checks and the load into SQL Server |
| `SQL/Select.sql` | The select query used in the project |
| `SQL/View.sql` | The reporting view built on the loaded table |
