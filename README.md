# FIFA World Cup 2026 Data Analysis

A Power BI report on the 2026 FIFA World Cup: tournament statistics, team performance and player metrics.

## What the report covers

Four pages:

1. **Home page**: host nations, match schedule, venues and key historical statistics.
2. **Overview**: headline tournament metrics (total goals, matches, players, average rating), top scorers, best national teams, goals by position and assists.
3. **Teams & Match Analysis**: team-level performance, offensive contribution, defensive activity (tackles, clearances, interceptions), disciplinary records, and offensive force measured with xG and xA.
4. **Player Performance**: top scorers and assists, xG against actual goals, and how marketing value relates to tournament performance.

Filters for team, position and player run across the report.

## Dashboard preview

Clean captures of each report page, cropped to the report canvas.

**Home page** — host nations, match schedule and venues, with the historical context the report opens on.

![Home page](Dashboard/Preview/Home_page.png)

**Overview** — tournament totals, top scorers, best national teams, goals by position and assists.

![Overview](Dashboard/Preview/Overview.png)

**Teams & Match Analysis** — offensive contribution, defensive activity, discipline and offensive force by team.

![Teams & Match Analysis](Dashboard/Preview/Teams_and_Match_Analysis.png)

**Player Performance** — top scorers and assists, xG against actual goals, and marketing value against tournament performance.

![Player Performance](Dashboard/Preview/Player_Performance.png)

## Repository contents

| Path | What it is |
| --- | --- |
| `Dashboard/Dashboard.pbix` | The Power BI report |
| `Dashboard/Screenshot/` | Page screenshots: `Home_page.png`, `Overview.png`, `Teams_and_Match_Analysis.png`, `Player_Performance.png` |
| `Dashboard/Logo/Logo.jpg` | Logo used in the report |
| `Python/Python_script.ipynb` | The Python notebook: data checks and the load into SQL Server |
| `SQL/Select.sql` | The select query used in the project |
| `SQL/View.sql` | The reporting view built on the loaded table |
