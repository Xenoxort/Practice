playlist_a = ["Intro", "Night Drive", "Solar", "Night Drive"]
playlist_b = ["solar", "After Hours", "intro", "After Hours"]

un_a = {t.lower() for t in playlist_a}
un_b = {t.lower() for t in playlist_b}

'''play_dict = {
    "both": sorted(un_a & un_b),
    "only_a": sorted(un_a - un_b),
    "only_b": sorted(un_b - un_a)
}'''
play_dict = {
    "both": sorted([t for t in un_a if t in un_b]),
    "only_a": sorted([t for t in un_a if t not in un_b]),
    "only_b": sorted([t for t in un_b if t not in un_a])
}


print(play_dict)





