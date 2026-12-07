# JML Synthetic Evidence

This folder contains fictional, synthetic records for the Nexa Financial Services JML control case study.

No real employee or customer information is used.

## Files

- `workforce-events.csv`: the authoritative fictional population of joiner, mover, and leaver events for the test period.

## Important

The workforce event file is the starting population for testing completeness. It does **not** prove that access was correctly provisioned, changed, or revoked. That requires comparison with access requests, approval records, system account data, and implementation logs.

All timestamps use South African Standard Time (SAST, UTC+02:00). Worker identifiers and source references are fictional.

## Scenario design

The population includes two joiners, two movers, and three leavers. It deliberately includes different notification lead times and an urgent leaver event. These variations will help us test the control design later; they do not, by themselves, establish a control failure.

## How to use this file

Treat each row as one workforce lifecycle event. Use `event_id` as the common reference when linking this population to access requests and implementation evidence in later files.
