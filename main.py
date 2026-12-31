import requests
import json

x = requests.get("https://data.hardchip.io/leaderboards?c=TriStateBufferChallenge&v=3&s=global-leaderboards")
print(x.content)