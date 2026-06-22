"""Simple script to *actually* randomize the draft order for our fantasy league."""

from fastapi import FastAPI
import numpy as np

LEAGUE_ID = 1374897766563581952
SLEEPER_URL = f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/users"


def main():

    # Use FastAPI to fetch the current league data
    print("Fetching league data!")
    sleeper = FastAPI()
    league_data = sleeper.get(SLEEPER_URL)
    print(f"league_data:\n{league_data}")


if __name__ == "__main__":
    main()
