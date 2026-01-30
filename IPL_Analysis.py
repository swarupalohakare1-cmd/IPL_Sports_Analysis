import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style('whitegrid')
plt.style.use('fivethirtyeight')

matches = pd.read_csv('matches.csv')
deliveries = pd.read_csv('deliveries.csv')

matches['city'].fillna('Unknown', inplace=True)
matches['method'].fillna('Non D/L', inplace=True)

success_ratio = matches.groupby('winner').count()['id'] / matches.groupby('team1').count()['id']
success_ratio_desc = success_ratio.sort_values(ascending=False)

plt.figure(figsize=(10,5))
sns.barplot(x=success_ratio_desc.index, y=success_ratio_desc.values, palette='viridis')
plt.title('Team Success Rate')
plt.xlabel('Team')
plt.ylabel('Win Ratio')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

titles = matches.groupby('season').tail(1)['winner'].value_counts()

plt.figure(figsize=(10,5))
sns.barplot(x=titles.index, y=titles.values, palette='coolwarm')
plt.title('Most IPL Titles Won')
plt.ylabel('Number of Seasons Won')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

batting_tot = deliveries.groupby('batter')['batsman_runs'].sum().reset_index(name='Runs')
top_batsmen = batting_tot.sort_values(by='Runs', ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(x='batter', y='Runs', data=top_batsmen, palette='plasma')
plt.title('Top 10 Batsmen')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

top_batsmen.to_csv('Top_Batsmen.csv', index=False)

batting_ings = deliveries.groupby(['match_id','batter'])['batsman_runs'].sum().reset_index()
balls_faced = deliveries.groupby(['match_id','batter'])['batsman_runs'].count().reset_index(name='Balls')

performance = pd.merge(batting_ings, balls_faced, on=['match_id','batter'])
performance['Strike Rate'] = performance['batsman_runs']*100 / performance['Balls']

top_performance = performance.sort_values('Strike Rate', ascending=False).head(10)

plt.figure(figsize=(10,5))
plt.scatter(top_performance['batter'], top_performance['Strike Rate'], s=top_performance['batsman_runs']*5, c='red', alpha=0.6)
plt.title('Top 10 Match Performances (Strike Rate)')
plt.xlabel('Batsman')
plt.ylabel('Strike Rate')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

bowling_wickets = deliveries[deliveries['dismissal_kind'] != 'run out']
top_bowlers = bowling_wickets.groupby('bowler')['dismissal_kind'].count().reset_index(name='Wickets').sort_values('Wickets', ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(x='bowler', y='Wickets', data=top_bowlers, palette='magma')
plt.title('Top 10 Bowlers')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

top_bowlers.to_csv('Top_Bowlers.csv', index=False)

season_runs = deliveries.merge(matches[['id','season']], left_on='match_id', right_on='id')
season_batting = season_runs.groupby(['season','batter'])['batsman_runs'].sum().reset_index()
top_season_batsmen = season_batting.sort_values(['season','batsman_runs'], ascending=[True, False]).groupby('season').head(3)

top_season_batsmen.to_csv('Season_Top_Batsmen.csv', index=False)

sns.catplot(x='batter', y='batsman_runs', col='season', data=top_season_batsmen,
            kind='bar', col_wrap=2, height=4, palette='Spectral')
plt.xticks(rotation=45)
plt.show()

over_summary = deliveries.groupby('over')[['total_runs','is_wicket','extra_runs','batsman_runs']].sum()

fig, axes = plt.subplots(2,2,figsize=(14,10))
fig.suptitle('Over by Over Analysis')

axes[0,0].plot(over_summary.index, over_summary['total_runs'], marker='o')
axes[0,0].set_title('Total Runs')
axes[0,0].set_xlabel('Over')
axes[0,0].set_ylabel('Runs')

axes[0,1].plot(over_summary.index, over_summary['is_wicket'], marker='o')
axes[0,1].set_title('Total Wickets')
axes[0,1].set_xlabel('Over')
axes[0,1].set_ylabel('Wickets')

axes[1,0].plot(over_summary.index, over_summary['extra_runs'], marker='o')
axes[1,0].set_title('Extra Runs')
axes[1,0].set_xlabel('Over')
axes[1,0].set_ylabel('Runs')

axes[1,1].plot(over_summary.index, over_summary['batsman_runs'], marker='o')
axes[1,1].set_title('Batsman Runs')
axes[1,1].set_xlabel('Over')
axes[1,1].set_ylabel('Runs')

plt.tight_layout()
plt.show()
print("IPL Analysis Completed Successfully!")
