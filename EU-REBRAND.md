# EUAddress Guard (EU rebrand of `geopy/geopy`)

- **Product name:** EUAddress Guard
- **Fork:** `ashwinsriramoju296/geopy-eu`
- **Upstream:** https://github.com/geopy/geopy
- **Buyer value:** Flags non-EU, out-of-box, low-precision and far-from-city geocodes before EU address data enters a CRM or billing system.
- **Licence:** MIT. Notice kept: Copyright (c) 2006-2018 geopy authors (see AUTHORS). Upstream licence file is unchanged. This fork does not claim original authorship of the upstream code.
- **Licence class:** closed-allowed (MIT: closed service allowed, notice kept, no original authorship claimed)
- **What changed versus upstream:** Added EU-REBRAND.md, EU address QA helpers in eudeploy/eu_geocode_guard.py (haversine distance, EU27 country and bounding-box check, coordinate-precision check, city-distance check) and a unittest suite in eudeploy/test_eu_geocode_guard.py, plus a Dockerfile. Upstream geopy code and licence are unchanged.
- **EU selling note:** Sold to EU logistics, utilities and public-sector teams that must keep address data and QA inside the EU; the image runs offline with no geocoding provider calls.

## Upgrade and test
- Module: `eudeploy/` (see file list in the commit).
- Run the test locally: `python3 -m unittest discover -s eudeploy -p "test_*.py" -v`
- `Dockerfile` is committed. It was NOT built here: no Docker daemon is available in this environment.
