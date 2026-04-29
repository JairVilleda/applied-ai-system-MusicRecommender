"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs, Song, UserProfile, Recommender


def main() -> None:
    songs = load_songs("data/songs.csv")

    profiles = [
        {
            "name": "High-Energy Pop",
            "genre": "pop",
            "mood": "happy",
            "energy": 0.85,
            "target_acousticness": 0.15
        },
        {
            "name": "Chill Lofi",
            "genre": "lofi",
            "mood": "chill",
            "energy": 0.38,
            "target_acousticness": 0.80
        },
        {
            "name": "High Energy Sad (Adversarial)",
            "genre": "blues",
            "mood": "sad",
            "energy": 0.95,
            "target_acousticness": 0.10
        },
        {
            "name": "Classical Conflict (Impossible Combo)",
            "genre": "classical",
            "mood": "energetic",
            "energy": 0.90,
            "target_acousticness": 0.10
        },
        {
            "name": "Extreme Low (0.0 Values)",
            "genre": "metal",
            "mood": "angry",
            "energy": 0.0,
            "target_acousticness": 0.0
        },
        {
            "name": "Extreme High (1.0 Values)",
            "genre": "electronic",
            "mood": "euphoric",
            "energy": 1.0,
            "target_acousticness": 1.0
        },
        {
            "name": "Case Sensitivity Test",
            "genre": "Pop",
            "mood": "Happy",
            "energy": 0.85,
            "target_acousticness": 0.15
        },
        {
            "name": "Balanced Neutral Test",
            "genre": "jazz",
            "mood": "melancholic",
            "energy": 0.5,
            "target_acousticness": 0.5
        }
    ]

    for p in profiles:
        print("\n" + "=" * 40)
        print("PROFILE:", p["name"])
        print("=" * 40)

        recs = recommend_songs(p, songs, k=5)

        for song, score, explanation in recs:
            print(f"{song['title']} - {score:.2f}")
            print(explanation)
            print()

    # --- Agentic Recommender Demo ---
    print("\n" + "=" * 50)
    print("  AGENTIC RECOMMENDER — FEEDBACK LOOP DEMO")
    print("=" * 50)

    song_objects = [Song(**s) for s in songs]
    rec = Recommender(song_objects)

    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.85,
        target_acousticness=0.15,
    )

    # ── Step 1: Before Learning ──────────────────────────
    print("\n[Before Learning]")
    print("  Weights:", {k: f"{v:.2f}" for k, v in rec.weights.items()})
    initial_recs = rec.recommend(user, k=5)
    for i, song in enumerate(initial_recs, 1):
        print(f"  {i}. {song.title} by {song.artist}  "
              f"(genre={song.genre}, energy={song.energy:.2f}, acousticness={song.acousticness:.2f})")

    # ── Step 2: Feedback Applied ─────────────────────────
    feedback = [(song, False) for song in initial_recs]
    rec.update_weights(feedback)

    print("\n[Feedback Applied]")
    print(f"  Signal : all {len(feedback)} recommendations disliked")
    print("  Weights after update:")
    for key, val in rec.weights.items():
        print(f"    {key:>14}: {val:.2f}")

    # ── Step 3: After Learning ───────────────────────────
    print("\n[After Learning]")
    new_recs = rec.recommend(user, k=5)
    for i, song in enumerate(new_recs, 1):
        print(f"  {i}. {song.title} by {song.artist}  "
              f"(genre={song.genre}, energy={song.energy:.2f}, acousticness={song.acousticness:.2f})")

    # --- Evaluation ---
    print("\n" + "=" * 50)
    print("  EVALUATION")
    print("=" * 50)

    # Behavior Shift
    initial_ids = [s.id for s in initial_recs]
    new_ids = [s.id for s in new_recs]
    k = len(initial_ids)
    overlap = len(set(initial_ids) & set(new_ids))
    overlap_score = overlap / k

    shared_ids = set(initial_ids) & set(new_ids)
    if shared_ids and k > 1:
        total_displacement = sum(
            abs(initial_ids.index(sid) - new_ids.index(sid)) for sid in shared_ids
        )
        rank_shift_score = total_displacement / (len(shared_ids) * (k - 1))
    else:
        rank_shift_score = 0.0

    print("\n[Behavior Shift]")
    print(f"  Before : {[s.title for s in initial_recs]}")
    print(f"  After  : {[s.title for s in new_recs]}")
    print(f"  Overlap: {overlap}/{k} songs in common")
    print(f"  Overlap Score  : {overlap_score:.2f}  (1.0 = same set, 0.0 = fully different)")
    print(f"  Rank Shift Score: {rank_shift_score:.2f}  (0.0 = same order, 1.0 = max reorder)")

    changed = [t for t in new_recs if t.id not in set(initial_ids)]
    dropped = [t for t in initial_recs if t.id not in set(new_ids)]
    if changed:
        print(f"  Added  : {[s.title for s in changed]}")
    if dropped:
        print(f"  Removed: {[s.title for s in dropped]}")

    # Stability Test
    run_a = rec.recommend(user, k=5)
    run_b = rec.recommend(user, k=5)
    stable = [s.id for s in run_a] == [s.id for s in run_b]
    print(f"\n[Determinism Check]")
    print(f"  Result: {'PASS — identical outputs across two runs' if stable else 'FAIL — outputs differ between runs'}")


if __name__ == "__main__":
    main()