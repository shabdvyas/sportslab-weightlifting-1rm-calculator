"""One-rep-max estimation and percentage training tables."""

def epley(weight, reps): return weight * (1 + reps / 30)
def brzycki(weight, reps): return weight * 36 / (37 - reps)
def lombardi(weight, reps): return weight * reps ** 0.10

def estimate(weight, reps):
    vals = {"Epley": epley(weight, reps), "Brzycki": brzycki(weight, reps),
            "Lombardi": lombardi(weight, reps)}
    vals["Average"] = sum(vals.values()) / 3
    return vals

def weight_for_reps(one_rm, reps):
    """Invert Epley."""
    return one_rm / (1 + reps / 30)

if __name__ == "__main__":
    for lift, w, r in [("Squat", 100, 5), ("Bench press", 70, 8), ("Deadlift", 140, 3)]:
        est = estimate(w, r)
        print(f"{lift}: {w} kg x {r} -> " +
              ", ".join(f"{k} {v:.1f} kg" for k, v in est.items()))
        one_rm = est["Average"]
        table = "  ".join(f"{p}%:{one_rm*p/100:.0f}" for p in range(50, 101, 10))
        print(f"  training loads (kg): {table}")
        reps_table = "  ".join(f"{n}RM:{weight_for_reps(one_rm,n):.0f}" for n in (1,3,5,8,10,12))
        print(f"  rep maxes (kg):      {reps_table}")
