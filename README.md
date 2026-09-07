# PassDesk

Next satellite passes from a public two-line element set.

**Why:** student CubeSat / ground-ops software looks like this — times and geometry, not a fake constellation company.
**Internship signal:** deterministic tests, coordinates, time.
**Dream:** spacecraft operations, slowly.

## v1
- Parse a TLE pair
- Mean motion → approximate period
- Print period and a simple next-pass *placeholder* using period only
  (full SGP4 pointing comes after the period test is green)

## Not v1
Mission control, licensed radio, "we operate a fleet."

## Run
```
python3 passes.py
python3 -m unittest test_passes.py
```

## Portfolio one-liner
PassDesk — TLE period for ISS-class mean motion matches ~92 minutes.
