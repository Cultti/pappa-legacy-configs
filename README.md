# Pappaliiga ET: Legacy settings

This repository is the source of truth for deployed server configs and Lua.
See `luascripts/README.md` for module behavior and integration requirements.

Competition defaults `legacy1`, `legacy3`, `legacy5`, `legacy6` and `legacy8` run at
**40 Hz**. Explicit 50 Hz alternatives are `legacy1_svfps50`,
`legacy3_svfps50`, `legacy5_svfps50`, `legacy6_svfps50` and `legacy8_svfps50`.
The old `_svfps40` names have been replaced by the unsuffixed defaults.
Config contents and Lua lists are retained by the rename; only selection names
change. Practice and trickjump configs retain their existing rates.

Run `python3 tests/config_rates_test.py` for naming/rate regression checks.
The main-branch sync workflow carries changes to `etl-stats-api` while
preserving its Lua module settings. Before deployment, verify that branch has
the same rate/name mapping and all expected modules. Restore the standard
engine separately from configuration changes; new recordings, not old demos,
reflect the effective server and upstream snapshot rates.

## Experimental automatic broadcast source

Broadcasting is opt-in: set `BROADCAST_ENABLED=true`, place `BROADCAST_SOURCE_FILE`
on local tmpfs, and select the committed `broadcast-lua-modules.txt` with
`+set g_luaModuleList broadcast-lua-modules.txt`. It preserves the normal Stats,
cup and highlights module order and appends the broadcast collector. Deploy the
entire frozen settings tree; the Stats objective IPC sender and collector must
come from the same revision. Disabled collectors do not publish telemetry.

The collector exports bounded roster/damage/kill/objective snapshots without GUIDs.
Its engine-persistent match identity survives Lua reloads and stopwatch halftime;
final intermission marks completion on the same snapshot timeline. A separate
forwarder handles authenticated transport, keeping HTTP outside game frames.
`pappabroadcast-tv.lua` belongs only on the private delayed relay and validates
camera commands before changing and confirming the actual spectator POV.

Run all `tests/*_test.lua` with Lua 5.4 and dkjson before deployment. Keep relay
access private, use an immutable reviewed artifact, and restart an opted-in game
source only after its active match/recorder work has drained. The pilot camera,
director and lifecycle service live in private `Cultti/ETLegacyAutoBroadcast`.

## Daily Christmas maps

Competition configs support `northpole`, `UJE_goldrush`, `UJE_oasis_xmas`, `fueldump_christmas`, `UJE_temple_xmas`, `UJE_baserace_christmas`.
Map-authored time limits and default mover scale are retained. The original
`UJE_xmas_maps.pk3` supplies Goldrush, Oasis and Temple together. Package hashes
and deployment evidence live in the provisioning Christmas release set.

Daily also includes winter Fuel Dump TE2 v2 (`sw_fueldump_te2_v2.pk3`).
Its map/vote name is `sw_fueldump_te2`; retain its authored 15-minute limit,
20-second Allied and 30-second Axis respawns, and default mover scale.

## Recovered 8on8 configuration


Select `legacy8` with `callvote config legacy8` or `ref config legacy8`.
For a dedicated instance use `serverconf: legacy8` in provisioning (Oksii's
`SERVERCONF=legacy8`). Keep at least 16 player slots plus spectator/recorder
headroom; the daily instance's 24 slots already provide this. Config selection
does not change the instance's slot count.

Recovered from `et.aukko.net:/home/etlserver/etlegacy/etmain/configs/legacy8.config`
on 2026-12-13 (SHA-256
`d157c27ef7639514cef22a3cbad5cdef72057fc13fa445b938d0914792b61d11`).
The `etlegacy-bu` copy has identical rules; only its registration Lua list is older.
Preserved 8on8 rules: two soldiers, one mortar and six landmines per team.
The current 6on6 config supplies maintained map rules, client restrictions,
Lua paths (Stats, combined fixes, balance, registration, ready and highlights),
revive settings and Lua-managed pause timing. Logs use `legacy8.log`.
The default follows the current 40 Hz policy; `legacy8_svfps50` selects 50 Hz
and matching client snaps explicitly.

Release the configs through the settings repository and its `etl-stats-api`
sync before selecting them on stats-enabled servers. Verify both new files
and their Lua paths in the deployed settings tree. Existing instances keep
their configured default until deliberately changed; schedule any required
restart after players and recorders are idle.

Validation on 2026-12-13: all three config regression tests passed. Both
variants loaded on oasis in an isolated loopback-only process using the running
daily container's engine and Lua files. The engine reported 40/50 Hz, two
soldiers, one mortar, six mines and all six Lua modules loaded successfully.
The test homepath was temporary and removed afterward; the production game's
selected config was unchanged. This startup check does not replace a full
16-player match acceptance test.
The main-branch sync workflow carries changes to `etl-stats-api` while
preserving its Lua module settings. Before deployment, verify that branch has
the same rate/name mapping and all expected modules. Restore the standard
engine separately from configuration changes; new recordings, not old demos,
reflect the effective server and upstream snapshot rates.
