CROSSINGS = [  # name, width m, elderly share, grade %, peds/hr, cycle s
    ("School Gate Rd", 14.0, 0.10, 0, 420, 90),
    ("Hospital Avenue", 21.0, 0.45, 2, 260, 100),
    ("Market Crossing", 11.0, 0.25, 0, 650, 80),
    ("Station Forecourt", 27.0, 0.20, -3, 900, 110),
    ("Old Town Lane", 7.5, 0.35, 4, 180, 70),
]

def design_speed(elderly_share):
    # blend 1.2 m/s standard with 0.9 m/s for elderly/children
    return 1.2 * (1 - elderly_share) + 0.9 * elderly_share

def timings(width, elderly_share, grade_pct):
    speed = design_speed(elderly_share)
    if grade_pct > 0: speed *= (1 - 0.02 * grade_pct)      # uphill slows walkers
    walk = 7.0                                              # minimum WALK interval
    clearance = width / speed                               # flashing don't walk
    buffer = 3.0                                            # buffer before conflicting green
    return speed, walk, clearance, walk + clearance + buffer

def main():
    print(f"{'Crossing':<20}{'Speed':>7}{'Walk':>6}{'Clear':>7}{'Total':>7}{'Cycle':>7}  Verdict")
    for name, width, elderly, grade, peds, cycle in CROSSINGS:
        speed, walk, clear, total = timings(width, elderly, grade)
        fits = total <= cycle * 0.55
        verdict = "fits parallel phase" if fits else "NEEDS longer cycle / refuge island"
        print(f"{name:<20}{speed:>6.2f}m{walk:>5.0f}s{clear:>6.1f}s{total:>6.1f}s{cycle:>6}s  {verdict}")
        if width > 18:
            half = width / 2
            _, _, clear_half, total_half = timings(half, elderly, grade)
            print(f"{'':<20}-> with median refuge: two {total_half:.1f}s stages instead of {total:.1f}s")
    print("\nRule used: clearance = crossing width / design walking speed,")
    print("design speed blended down from 1.2 m/s as elderly share rises.")

if __name__ == "__main__":
    main()
