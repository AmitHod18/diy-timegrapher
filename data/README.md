# Data

## File naming

`YYYY-MM-DD_<watch>_<position>.wav`, for example `2026-12-05_lilac_dialup.wav`.

Positions: `dialup`, `dialdown`, `crowndown`, `crownup`, `crownleft`, `crownright`.

## Measurement log

Every recording gets a row in `measurements.csv`, including recordings that
failed. Note what went wrong in the `notes` column; that history is part of
the project.

Raw WAV files are ignored by git by default because they're large. Commit the
ones you want to keep on purpose: `git add -f data/raw/<file>.wav`.
