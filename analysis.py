import pandas as pd
import matplotlib.pyplot as plt
#load dataset
df=pd.read_csv("matches.csv")
while True:
    print("\n=====IPL ANALYTICS DASHBOARD====")
    print("1.Team wins analysis")
    print("2.Toss impact analysis")
    print("3.Top scorers")
    print("4.Highest individual scores")
    print("5.Player of match leaders")
    print("6.Venue analysis")
    print("7.Exit")

    choice=input("\nEnter choice:")
    if choice=="1":
        wins=df["match_winner"].value_counts()
        print("\nTeam wins:\n")
        print(wins)

        wins.plot(kind="bar")
        plt.title("IPL 2025 TEAM WINS")
        plt.xlabel("Team")
        plt.ylabel("Wins")
        plt.show()

    elif choice=="2":
        toss_wins=(df["toss_winner"]==df["match_winner"]).sum()
        percentage=(toss_wins/len(df))*100
        print(f"\nToss winner won {percentage:.2f}% matches")
    
    elif choice=="3":
        scorers=(
            df["top_scorer"].value_counts().head(10)
        )
        print("\nTop scorers:\n")
        print(scorers)
    
        scorers.plot(kind="bar")
        plt.title("TOP 10 SCORERS")
        plt.xlabel("Player")
        plt.ylabel("Matches as top scorer")
        plt.show()

    elif choice=="4":
        highest=(
            df[
                ["top_scorer","highscore"]
            ].sort_values(by="highscore",
                          ascending=False
            )
        )
        print("\nHighest scores:\n")
        print(highest.head(10))

    elif choice=="5":
        pom=(
            df["player_of_the_match"].value_counts().head(10)
        )
        print("\nPlayer of the match leaders:\n")
        print(pom)

        pom.plot(kind="bar")
        plt.title("Most player of match awards")
        plt.xlabel("Player")
        plt.ylabel("Awards")
        plt.show()
    
    elif choice=="6":
        venues=(
            df["venue"].value_counts()
        )
        print("\nVenue analysis:\n")
        print(venues)

        venues.plot(kind="bar")
        plt.title("Matches played at venues")
        plt.xlabel("Venue")
        plt.ylabel("Matches")
        plt.show()
    
    elif choice=="7":
        print("\nThank you!")
        break
    else:
        print("\nInvalid choice")




