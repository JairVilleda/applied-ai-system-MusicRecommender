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
    print("\n" + "=" * 40)
    print("AGENTIC RECOMMENDER DEMO")
    print("=" * 40)

    song_objects = [Song(**s) for s in songs]
    rec = Recommender(song_objects)

    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.85,
        target_acousticness=0.15,
    )

    print("\n[Initial Recommendations]")
    initial_recs = rec.recommend(user, k=5)
    for song in initial_recs:
        print(f"  {song.title} by {song.artist}")

    feedback = [(song, False) for song in initial_recs]
    rec.update_weights(feedback)

    print("\n[Updated Weights]")
    for key, val in rec.weights.items():
        print(f"  {key}: {val:.2f}")

    print("\n[New Recommendations After Feedback]")
    new_recs = rec.recommend(user, k=5)
    for song in new_recs:
        print(f"  {song.title} by {song.artist}")

    # --- Evaluation ---
    print("\n" + "=" * 40)
    print("EVALUATION")
    print("=" * 40)

    # Behavior Shift Test
    initial_ids = {song.id for song in initial_recs}
    new_ids = {song.id for song in new_recs}
    overlap = len(initial_ids & new_ids)
    shift_score = 1 - (overlap / len(initial_ids))
    print(f"\n[Behavior Shift Test]")
    print(f"  Initial : {[s.title for s in initial_recs]}")
    print(f"  New     : {[s.title for s in new_recs]}")
    print(f"  Overlap : {overlap}/{len(initial_ids)} songs in common")
    print(f"  Shift Score: {shift_score:.2f}  (0 = identical, 1 = completely different)")

    # Stability Test
    run_a = rec.recommend(user, k=5)
    run_b = rec.recommend(user, k=5)
    stable = [s.id for s in run_a] == [s.id for s in run_b]
    print(f"\n[Stability Test]")
    print(f"  Run 1: {[s.title for s in run_a]}")
    print(f"  Run 2: {[s.title for s in run_b]}")
    print(f"  Result: {'STABLE — outputs are identical' if stable else 'UNSTABLE — outputs differ'}")


if __name__ == "__main__":
    main()