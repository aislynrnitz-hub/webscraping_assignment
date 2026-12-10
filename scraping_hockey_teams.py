#import all the necessary libraries needed for webscraping, creating a dataframe, and joining urls
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from team import team_season

#sets the url equal to the webscraping site that contains the hockey teams and sets the page number equal to 1
url = "https://www.scrapethissite.com/pages/forms/"
page_number = 1

#creates an empty list to store each of the team objects in
teams = [] 

#creates a loop that will last until all the pages have been scraped (note there was a hard coding of page number
#because stopping it after page 24 as there was a page 25 found that contained no information so I stopped it early)
while page_number <= 24:
    print(f"Scraping page {page_number}...")
    current_url = url
    #sets the response equal to the request of the url, sets a timer that will timeout after 10 seconds,
    #also sets a parameter to increment the page number so that it can scrap all the pages,
    #and raises an error if the request fails
    response = requests.get(url, params={"page_num": page_number}, timeout = 10)
    response.raise_for_status()
    #converts the html into a searchable beautiful soup object
    soup = BeautifulSoup(response.text, "html.parser")

    #finds all the rows contained in the table that have the class of team
    rows = soup.select("table.table tr.team")

    #if no rows are found the loop breaks and the scraping is complete
    if not rows:
        break

    #goes through each row and finds the information for each of the variables needed to create an object of the team
    for card in rows:
        #find name
        name = card.select_one("td.name").get_text(strip=True)
        #Find year
        year = card.select_one("td.year").get_text(strip=True)
        #find wins
        wins = card.select_one("td.wins").get_text(strip=True)
        #find losses
        losses = card.select_one("td.losses").get_text(strip=True)
        #find otl
        otl = card.select_one("td.ot-losses").get_text(strip=True)
        #find win percentage
        winpct = float(card.select_one("td.pct").get_text(strip=True))
        #find goals for
        gf = card.select_one("td.gf").get_text(strip=True)
        #find goals against
        ga = card.select_one("td.ga").get_text(strip=True)

        #creates an object of the team_season class and passes in the variables that were found above
        team_ssn = team_season(name, year, wins, losses, otl, winpct, gf, ga)

        #appends each object to a list of teams
        teams.append(team_ssn)
    #increments the page number by 1 so that it can continue onto the next page and scrape all the pages
    page_number += 1

#if there are teams in the list of teams, this will create a list of winning teams,
#find the team with the most wins, the highest win percentage, and greatest goal differential.
if teams:
    winning_teams = []
    for team in teams:
        if team.winningrecord():
            winning_teams.append(team)
    most_wins = max(teams, key=lambda team: team.wins)
    highest_winpct = max(teams, key=lambda team: team.winpct)
    greatest_goaldif = max(teams, key=lambda team: team.goaldifferential())

    #prints out the number of records collected, the number of winning teams, and the 
    #team name and year of the teams with the most wins, highest win percentage, and greatest goal differential
    print()
    print(f"Records collected: {len(teams)}")
    print(f"Team-seasons with winning records: {len(winning_teams)}")
    print(f"Team-season with the most wins: {most_wins.name} {most_wins.year}")
    print(f"Team-season with the highest win percentage: {highest_winpct.name} {highest_winpct.year}")
    print(f"Team-season with the greatest goal differential: {greatest_goaldif.name} {greatest_goaldif.year}")

#if no teams are found in the list teams, it will print this message
else:
    print("No team-seasons were found.")

#creates a empty list to store the dictionaries of each team object in it
team_dictionaries = []
#for each team object in the list of teams, it will convert the object into a dictionary
#using the method in team.py and append it to the list of team_dictionaries
for team in teams:
    team_dictionary = team.convert_to_dict()
    team_dictionaries.append(team_dictionary)

#creates a dataframe using the team_dictionaries list
teams_df = pd.DataFrame(team_dictionaries)

#saves that dataframe to a csv file named hockey_team_statistics.csv without having an index column
teams_df.to_csv(
    "hockey_team_statistics.csv",
    index=False
)