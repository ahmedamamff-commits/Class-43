import numpy as np

print("=" * 55)
print("     OLYMPIC MEDAL ANALYZER ACROSS 4 OLYMPIC EVENTS: USA, CHINA, RUSSIA, UK, AUSTRALIA")
print("=" * 55)

#MATCH DATA
#Scores for each country across 10 events
USA_scores    = np.array([287, 312, 198, 345])
australia_scores = np.array([265, 334, 201, 298])
Russia_scores = np.array([275, 320, 210, 310])
UK_scores = np.array([260, 310, 205, 300])
China_scores = np.array([290, 330, 220, 320])
match_labels    = [f"Match {i}" for i in range(1,11)]

print("\n RAW SCORECARD")
print(f"{'Match' :<10} {'USA':>8} {'Australia':>12} {'Winner':>10}")
print("-" * 42)
for i in range(len(USA_scores)):
    winner = "USA" if USA_scores[i] > australia_scores[i] else "Australia"
    print(f"{match_labels[i]:<10} {USA_scores[i]:>8} {australia_scores[i]:>12} {winner:>10}")

#USA STATS
print("\n USA - PERFORMANCE STATS")
print("-" * 35)
print(f" Average Score : {np.mean(USA_scores):.1f}")
print(f" Highest Score : {np.max(USA_scores)} (Match {np.argmax(USA_scores)+1})")
print(f"  Lowest Score  : {np.min(USA_scores)} (Match {np.argmin(USA_scores)+1})")
print(f"  Std Deviation  : {np.std(USA_scores):.1f} (consistency measure)")
print(f"  Total Runs  : {np.sum(USA_scores)}")

#Top 3 scores using sort + reverse slice
USA_top3_scores = np.sort(USA_scores)[::-1][:3]
USA_top3_idx    = np.argsort(USA_scores)[::-1][:3]
print(f"\n Top 3 Scores : {USA_top3_scores}")
print(f" In Matches  : {[f'Match {i+1}' for i in USA_top3_idx]}")

#AUSTRALIA STATS
print("\n AUSTRALIA - PERFORMANCE STATS")
print("-" * 35)
print(f"  Average Score  : {np.mean(australia_scores):.1f}")
print(f"  Highest Score  : {np.max(australia_scores)} (Match {np.argmax(australia_scores)+1})")
print(f" Lowest Score  : {np.min(australia_scores)} (Match {np.argmin(australia_scores)+1})")
print(f"  Std Deviation  : {np.std(australia_scores):.1f}")
print(f"  Total Runs   : {np.sum(australia_scores)}")

aus_top3_scores = np.sort(australia_scores)[::-1][:3]
aus_top3_idx = np.argsort(australia_scores)[::-1][:3]
print(f"\n Top 3 Scores : {aus_top3_scores}")
print(f" In Matches  : {[f'Match {i+1}' for i in aus_top3_idx]}")

#CHINA STATS
print("\n CHINA - PERFORMANCE STATS")
print("-" * 35)
print(f"  Average Score  : {np.mean(China_scores):.1f}")
print(f"  Highest Score  : {np.max(China_scores)} (Match {np.argmax(China_scores)+1})")
print(f"  Lowest Score  : {np.min(China_scores)} (Match {np.argmin(China_scores)+1})")
print(f"  Std Deviation  : {np.std(China_scores):.1f}")
print(f"  Total Runs   : {np.sum(China_scores)}")

china_top3_scores = np.sort(China_scores)[::-1][:3]
china_top3_idx = np.argsort(China_scores)[::-1][:3]
print(f"\n Top 3 Scores : {china_top3_scores}")
print(f" In Matches  : {[f'Match {i+1}' for i in china_top3_idx]}")

#RUSSIA STATS
print("\n RUSSIA - PERFORMANCE STATS")
print("-" * 35)
print(f"  Average Score  : {np.mean(Russia_scores):.1f}")
print(f"  Highest Score  : {np.max(Russia_scores)} (Match {np.argmax(Russia_scores)+1})")
print(f"  Lowest Score  : {np.min(Russia_scores)} (Match {np.argmin(Russia_scores)+1})")
print(f"  Std Deviation  : {np.std(Russia_scores):.1f}")
print(f"  Total Runs   : {np.sum(Russia_scores)}")

russia_top3_scores = np.sort(Russia_scores)[::-1][:3]
russia_top3_idx = np.argsort(Russia_scores)[::-1][:3]
print(f"\n Top 3 Scores : {russia_top3_scores}")
print(f" In Matches  : {[f'Match {i+1}' for i in russia_top3_idx]}")

#UK STATS
print("\n UK - PERFORMANCE STATS")
print("-" * 35)
print(f"  Average Score  : {np.mean(UK_scores):.1f}")
print(f"  Highest Score  : {np.max(UK_scores)} (Match {np.argmax(UK_scores)+1})")
print(f"  Lowest Score  : {np.min(UK_scores)} (Match {np.argmin(UK_scores)+1})")
print(f"  Std Deviation  : {np.std(UK_scores):.1f}")
print(f"  Total Runs   : {np.sum(UK_scores)}")

uk_top3_scores = np.sort(UK_scores)[::-1][:3]
uk_top3_idx = np.argsort(UK_scores)[::-1][:3]
print(f"\n Top 3 Scores : {uk_top3_scores}")
print(f" In Matches  : {[f'Match {i+1}' for i in uk_top3_idx]}")