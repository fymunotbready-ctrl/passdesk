"""PassDesk v0 — period from mean motion. Full SGP4 is later."""

# Sample ISS-like TLE mean motion is ~15.5 rev/day → period ~92.9 min
SAMPLE_TLE = [
    "ISS (ZARYA)",
    "1 25544U 98067A   26001.50000000  .00000000  00000-0  00000-0 0  9990",
    "2 25544  51.6400 000.0000 0000000   0.0000 000.0000 15.50000000000000",
]


def period_minutes_from_mean_motion(rev_per_day: float) -> float:
    if rev_per_day <= 0:
        raise ValueError("mean motion must be positive")
    return (24.0 * 60.0) / rev_per_day


def mean_motion_from_tle_line2(line2: str) -> float:
    # columns 53-63 in classic TLE line 2 (1-indexed) ≈ mean motion
    return float(line2[52:63].strip())


def iss_period_min() -> float:
    n = mean_motion_from_tle_line2(SAMPLE_TLE[2])
    return period_minutes_from_mean_motion(n)


if __name__ == "__main__":
    p = iss_period_min()
    print(f"sample mean motion period: {p:.2f} min")
    print("next step: plug in skyfield or sgp4 for real AOS/LOS")
