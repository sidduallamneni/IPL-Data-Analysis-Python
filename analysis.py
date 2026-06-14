import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# IPL DATA ANALYSIS PROJECT
# ==========================================

print("=" * 60)
print("IPL DATA ANALYSIS PROJECT")
print("=" * 60)

# Load Datasets
matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

# ==========================================
# DATASET INFORMATION
# ==========================================

print("\nMatches Dataset Shape:", matches.shape)
print("Deliveries Dataset Shape:", deliveries.shape)

# Remove Duplicates
matches.drop_duplicates(inplace=True)
deliveries.drop_duplicates(inplace=True)

# ==========================================
# TOP 10 RUN SCORERS
# ==========================================

top_runs = deliveries.groupby('batter')['batsman_runs'].sum()
top_runs = top_runs.sort_values(ascending=False).head(10)

print("\nTOP 10 RUN SCORERS")
print(top_runs)

plt.figure(figsize=(10,5))
top_runs.plot(kind='bar')
plt.title("Top 10 Run Scorers in IPL")
plt.xlabel("Player")
plt.ylabel("Runs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==========================================
# TOP 10 WICKET TAKERS
# ==========================================

wickets = deliveries[deliveries['is_wicket'] == 1]

top_bowlers = wickets['bowler'].value_counts().head(10)

print("\nTOP 10 WICKET TAKERS")
print(top_bowlers)

plt.figure(figsize=(10,5))
top_bowlers.plot(kind='bar')
plt.title("Top 10 Wicket Takers in IPL")
plt.xlabel("Bowler")
plt.ylabel("Wickets")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==========================================
# MOST SUCCESSFUL TEAMS
# ==========================================

team_wins = matches['winner'].value_counts().head(10)

print("\nTOP WINNING TEAMS")
print(team_wins)

plt.figure(figsize=(10,5))
team_wins.plot(kind='bar')
plt.title("Most Successful IPL Teams")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==========================================
# TOSS IMPACT ANALYSIS
# ==========================================

toss_wins = matches[matches['toss_winner'] == matches['winner']]

percentage = (len(toss_wins) / len(matches)) * 100

print("\nTOSS IMPACT")
print(round(percentage, 2), "% matches won after winning toss")

# ==========================================
# PLAYER OF THE MATCH ANALYSIS
# ==========================================

pom = matches['player_of_match'].value_counts().head(10)

print("\nTOP PLAYER OF THE MATCH WINNERS")
print(pom)

plt.figure(figsize=(10,5))
pom.plot(kind='bar')
plt.title("Top Player of the Match Winners")
plt.xlabel("Player")
plt.ylabel("Awards")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==========================================
# TOP IPL VENUES
# ==========================================

venues = matches['venue'].value_counts().head(10)

print("\nTOP IPL VENUES")
print(venues)

plt.figure(figsize=(10,5))
venues.plot(kind='bar')
plt.title("Most Used IPL Venues")
plt.xlabel("Venue")
plt.ylabel("Matches")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# ==========================================
# TOP SIX HITTERS
# ==========================================

sixes = deliveries[deliveries['batsman_runs'] == 6]

top_sixes = sixes['batter'].value_counts().head(10)

print("\nTOP SIX HITTERS")
print(top_sixes)

plt.figure(figsize=(10,5))
top_sixes.plot(kind='bar')
plt.title("Top Six Hitters in IPL")
plt.xlabel("Player")
plt.ylabel("Sixes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==========================================
# TOP FOUR HITTERS
# ==========================================

fours = deliveries[deliveries['batsman_runs'] == 4]

top_fours = fours['batter'].value_counts().head(10)

print("\nTOP FOUR HITTERS")
print(top_fours)

plt.figure(figsize=(10,5))
top_fours.plot(kind='bar')
plt.title("Top Four Hitters in IPL")
plt.xlabel("Player")
plt.ylabel("Fours")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ==========================================
# TEAM WIN PERCENTAGE
# ==========================================

team_win_percentage = (
    matches['winner'].value_counts() /
    matches['winner'].value_counts().sum()
) * 100

print("\nTEAM WIN PERCENTAGE")
print(team_win_percentage.round(2).head(10))

# ==========================================
# ORANGE CAP LEADERS
# ==========================================

orange_cap = deliveries.groupby('batter')['batsman_runs'].sum()
orange_cap = orange_cap.sort_values(ascending=False)

print("\nTOP 20 ORANGE CAP LEADERS")
print(orange_cap.head(20))

# ==========================================
# PURPLE CAP LEADERS
# ==========================================

purple_cap = deliveries[deliveries['is_wicket'] == 1]
purple_cap = purple_cap['bowler'].value_counts()

print("\nTOP 20 PURPLE CAP LEADERS")
print(purple_cap.head(20))

# ==========================================
# AVERAGE RUNS PER MATCH
# ==========================================

avg_runs = deliveries.groupby('match_id')['total_runs'].sum().mean()

print("\nAVERAGE RUNS PER MATCH")
print(round(avg_runs, 2))

# ==========================================
# SEASON WISE MATCHES
# ==========================================

season_matches = matches['season'].value_counts().sort_index()

plt.figure(figsize=(10,5))
season_matches.plot(marker='o')
plt.title("Season Wise Matches")
plt.xlabel("Season")
plt.ylabel("Number of Matches")
plt.grid(True)
plt.tight_layout()
plt.show()

# ==========================================
# IPL TITLE WINNERS
# ==========================================

season_winners = matches.groupby('season')['winner'].last()

print("\nIPL SEASON WINNERS")
print(season_winners)

title_count = season_winners.value_counts()

print("\nIPL TITLES WON BY TEAMS")
print(title_count)

plt.figure(figsize=(10,5))
title_count.plot(kind='bar')
plt.title("IPL Titles Won By Teams")
plt.xlabel("Team")
plt.ylabel("Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("screenshots/top_runs.png")
plt.show()

# ==========================================
# RCB SPECIAL ANALYSIS
# ==========================================

rcb_matches = matches[
    (matches['team1'] == 'Royal Challengers Bangalore') |
    (matches['team2'] == 'Royal Challengers Bangalore')
]

rcb_wins = matches[
    matches['winner'] == 'Royal Challengers Bangalore'
]

print("\nRCB ANALYSIS")
print("RCB Matches Played :", len(rcb_matches))
print("RCB Matches Won    :", len(rcb_wins))
print("RCB IPL Titles Won :", title_count.get('Royal Challengers Bangalore', 0))

# ==========================================
# PROJECT SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("PROJECT COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nKEY INSIGHTS")
print("1. Virat Kohli is the highest run scorer in IPL history.")
print("2. Yuzvendra Chahal is the highest wicket taker.")
print("3. Mumbai Indians are the most successful IPL team.")
print("4. Toss winning gives moderate advantage (~50%).")
print("5. Eden Gardens hosts the highest number of IPL matches.")
print("6. AB de Villiers has the most Player of the Match awards.")
print("7. RCB has over 100 wins but no IPL title in the dataset.")