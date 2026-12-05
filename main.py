
import requests
import pandas as pd
from bs4 import BeautifulSoup
from team_season import TeamSeason

# Initialize Variables
page_number = 1
team_seasons = []

# Create While loop that is true until their are no more rows of teams on the page (line 20).
# Add teams data to object. Continues to next page.
while True:
    url = f"https://www.scrapethissite.com/pages/forms/?page_num={page_number}&per_page=100"
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    team_rows = soup.select('tr.team')

    if len(team_rows) == 0:
        break

    for team_row in team_rows:
        team_name = team_row.select_one('td.name').get_text(strip=True)

        year = team_row.select_one('td.year').get_text(strip=True)

        wins = team_row.select_one('td.wins').get_text(strip=True)

        losses = team_row.select_one('td.losses').get_text(strip=True)

        overtime_losses = team_row.select_one(
            'td.ot-losses').get_text(strip=True) or '0'

        win_percentage = team_row.select_one('td.pct').get_text(strip=True)

        goals_for = team_row.select_one('td.gf').get_text(strip=True)

        goals_against = team_row.select_one('td.ga').get_text(strip=True)

        team_season = TeamSeason(
            team_name,
            year,
            wins,
            losses,
            overtime_losses,
            win_percentage,
            goals_for,
            goals_against,
        )

        team_seasons.append(team_season)

    page_number += 1


# Convert objects to dictionaries and save to CSV
team_data = []

for team in team_seasons:
    team_dict = team.to_dict()
    team_data.append(team_dict)

df = pd.DataFrame(team_data)
df.to_csv("hockey_team_statistics.csv", index=False)


# Scraping summary
print("\nScraping Summary")
print("-----------------------------")

# Total number of records
total_records = len(team_seasons)
print("Total records:", total_records)

# Number of winning team-seasons
winning_records = 0

for team in team_seasons:
    if team.has_winning_record():
        winning_records += 1

print("Winning records:", winning_records)

# Team-season with the most wins
most_wins = max(team_seasons, key=lambda team: team.wins)
print("Most wins:", most_wins.team_name, most_wins.year, most_wins.wins)

# Team-season with the highest win percentage
highest_win_percentage = max(
    team_seasons, key=lambda team: team.win_percentage
)
print("Highest win percentage:",
      highest_win_percentage.team_name,
      highest_win_percentage.year,
      highest_win_percentage.win_percentage)

# Team-season with the greatest goal differential
greatest_goal_difference = max(
    team_seasons, key=lambda team: team.calculate_goal_diff()
)
print("Greatest goal differential:",
      greatest_goal_difference.team_name,
      greatest_goal_difference.year,
      greatest_goal_difference.calculate_goal_diff())
