# FIFA World Cup 2026 Data Analysis

A Power BI report on the 2026 FIFA World Cup: tournament statistics, team performance and player metrics.

## What the report covers

Four pages:

1. **Home page**: host nations, match schedule, venues and key historical statistics.
2. **Overview**: headline tournament metrics (total goals, matches, players, average rating), top scorers, best national teams, goals by position and assists.
3. **Teams & Match Analysis**: team-level performance, offensive contribution, defensive activity (tackles, clearances, interceptions), disciplinary records, and offensive force measured with xG and xA.
4. **Player Performance**: top scorers and assists, xG against actual goals, and how marketing value relates to tournament performance.

Filters for team, position and player run across the report.

## Repository contents

| Path | What it is |
| --- | --- |
| `Dashboard/Dashboard.pbix` | The Power BI report |
| `Dashboard/Screenshot/` | Page screenshots: `Home_page.png`, `Overview.png`, `Teams_and_Match_Analysis.png`, `Player_Performance.png` |
| `Dashboard/Logo/Logo.jpg` | Logo used in the report |
| `Python/Python_script.ipynb` | The Python notebook: data checks and the load into SQL Server |
| `Python/Untitled.ipynb` | The same notebook with its cells split differently, kept for reference |
| `SQL/Select.sql` | The select query used in the project |
| `SQL/View.sql` | The reporting view built on the loaded table |
