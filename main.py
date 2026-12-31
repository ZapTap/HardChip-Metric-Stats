import requests

x = requests.get("https://data.hardchip.io/leaderboards?c="+"JKLatchChallenge"+"&v=3&s=global-leaderboards")
arr = [[0 for _ in range(4)] for _ in range(4)]

for MetricLeaderboard in [[0, "TickLeaderboard"], [1, "BlockLeaderboard"], [2, "VolumeLeaderboard"], [3, "TransistorLeaderboard"]]:
	y = x.json()["metricLeaderboards"][MetricLeaderboard[1]][0] # TODO: Decide if [0] or [0..99][0]
	for Metric in [[0, "TC"], [1, "BC"], [2, "VC"], [3, "TrC"]]:
		arr[MetricLeaderboard[0]][Metric[0]] = y["AM"][Metric[1]]

print(arr)
# print("Tick:", x.json()["metricLeaderboards"]["TickLeaderboard"][0]["AM"]["TC"])
# print("Block:", x.json()["metricLeaderboards"]["TickLeaderboard"][0]["AM"]["BC"])
# print("Volume:", x.json()["metricLeaderboards"]["TickLeaderboard"][0]["AM"]["VC"])
# print("MOS:", x.json()["metricLeaderboards"]["TickLeaderboard"][0]["AM"]["TrC"])