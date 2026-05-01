"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs, Song, UserProfile, Recommender


def print_profile_inputs(profile) -> None:
    print("\n[Input]")
    fields = profile.items() if isinstance(profile, dict) else vars(profile).items()
    for key, val in fields:
        if key != "name":
            print(f"  {key}: {val}")


def run_profile_tests(songs: list) -> None:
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
        print("\n" + "=" * 8)
        print("PROFILE:", p["name"])
        print("=" * 8)
        print_profile_inputs(p)

        recs = recommend_songs(p, songs, k=5)

        for song, score, explanation in recs:
            print(f"{song['title']} - {score:.2f}")
            print(explanation)
            print()


def run_agentic_demo(songs: list) -> None:
    song_objects = [Song(**s) for s in songs]

    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.85,
        target_acousticness=0.15,
    )

    def run_scenario(label, rec, build_feedback, profile):
        print("\n" + "─" * 50)
        print(f"  {label}")
        print("─" * 50)

        # ── Step 1: Before Learning ──────────────────────
        print("\n[Before Learning]")
        print("  Weights:", {k: f"{v:.2f}" for k, v in rec.weights.items()})
        initial_recs = rec.recommend(profile, k=5)
        for i, song in enumerate(initial_recs, 1):
            print(f"  {i}. {song.title} by {song.artist}  "
                  f"(genre={song.genre}, energy={song.energy:.2f}, acousticness={song.acousticness:.2f})")

        # ── Step 2: Feedback Applied ─────────────────────
        feedback = build_feedback(initial_recs)
        rec.update_weights(feedback)
        liked_count = sum(1 for _, liked in feedback if liked)
        disliked_count = len(feedback) - liked_count

        print("\n[Feedback Applied]")
        print(f"  Signal : {liked_count} liked, {disliked_count} disliked")
        print("  Weights after update:")
        for key, val in rec.weights.items():
            print(f"    {key:>14}: {val:.2f}")

        # ── Step 3: After Learning ────────────────────────
        print("\n[After Learning]")
        new_recs = rec.recommend(profile, k=5)
        for i, song in enumerate(new_recs, 1):
            print(f"  {i}. {song.title} by {song.artist}  "
                  f"(genre={song.genre}, energy={song.energy:.2f}, acousticness={song.acousticness:.2f})")

        # ── Evaluation ────────────────────────────────────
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

        changed = [s for s in new_recs if s.id not in set(initial_ids)]
        dropped = [s for s in initial_recs if s.id not in set(new_ids)]
        if changed:
            print(f"  Added  : {[s.title for s in changed]}")
        if dropped:
            print(f"  Removed: {[s.title for s in dropped]}")

        print("\n[Determinism Check]")
        run_a = rec.recommend(profile, k=5)
        run_b = rec.recommend(profile, k=5)
        stable = [s.id for s in run_a] == [s.id for s in run_b]
        print(f"  Result: {'PASS — identical outputs across two runs' if stable else 'FAIL — outputs differ between runs'}")

    # ── Profile 1: High-Energy Pop ────────────────────────────
    print("\n" + "=" * 50)
    print("  USER PROFILE: High-Energy Pop")
    print("=" * 50)
    print_profile_inputs(user)

    # ── Scenario 1: All Disliked ──────────────────────────────
    run_scenario(
        "[ALL DISLIKED FEEDBACK TEST]",
        Recommender(song_objects),
        lambda recs: [(song, False) for song in recs],
        user,
    )

    # ── Scenario 2: All Liked ─────────────────────────────────
    run_scenario(
        "[ALL LIKED FEEDBACK TEST]",
        Recommender(song_objects),
        lambda recs: [(song, True) for song in recs],
        user,
    )

    # ── Scenario 3: Mixed Feedback ────────────────────────────
    run_scenario(
        "[MIXED FEEDBACK TEST]",
        Recommender(song_objects),
        lambda recs: [(song, i < 2) for i, song in enumerate(recs)],
        user,
    )

    # ── Profile 2: Chill Jazz ─────────────────────────────────
    print("\n" + "=" * 50)
    print("  USER PROFILE: Chill Jazz")
    print("=" * 50)

    chill_jazz = UserProfile(
        favorite_genre="jazz",
        favorite_mood="melancholic",
        target_energy=0.3,
        target_acousticness=0.7,
    )
    print_profile_inputs(chill_jazz)

    # ── Scenario 1: All Disliked ──────────────────────────────
    run_scenario(
        "[ALL DISLIKED FEEDBACK TEST]",
        Recommender(song_objects),
        lambda recs: [(song, False) for song in recs],
        chill_jazz,
    )

    # ── Scenario 2: All Liked ─────────────────────────────────
    run_scenario(
        "[ALL LIKED FEEDBACK TEST]",
        Recommender(song_objects),
        lambda recs: [(song, True) for song in recs],
        chill_jazz,
    )

    # ── Scenario 3: Mixed Feedback ────────────────────────────
    run_scenario(
        "[MIXED FEEDBACK TEST]",
        Recommender(song_objects),
        lambda recs: [(song, i < 2) for i, song in enumerate(recs)],
        chill_jazz,
    )


def main() -> None:
    print("\n" + "=" * 50)
    print("  MUSIC RECOMMENDER SIMULATION")
    print("=" * 50)
    print("\nSelect a mode:")
    print("  1 — Run profile stress tests, then agentic demo")
    print("  2 — Skip profile tests, go straight to agentic demo")
    print()

    while True:
        choice = input("Enter 1 or 2: ").strip()
        if choice in ("1", "2"):
            break
        print("  Invalid choice. Please enter 1 or 2.")

    songs = load_songs("data/songs.csv")

    if choice == "1":
        print("\n" + "=" * 50)
        print("PROFILE STRESS TESTS")
        print("=" * 50)
        run_profile_tests(songs)

    print("\n" + "=" * 50)
    print("AGENTIC RECOMMENDER DEMO")
    print("=" * 50)
    run_agentic_demo(songs)


if __name__ == "__main__":
    main()
