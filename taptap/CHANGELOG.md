# Changelog

## 0.3.6

- `taptap_watchdog` is optional (defaults to 900 s), so a configuration copied from the upstream add-on saves without changes

## 0.3.5

- Fork of litinoveweedle TapTap add-on 0.3.4 (taptap-mqtt 0.2.6, taptap 0.2.6)
- FIX: taptap binary stopped reporting after ~64 KiB of stderr output (pipe was never read) – stderr is now drained
  and logged with the `taptap:` prefix
- NEW: `taptap_watchdog` option – restart only the taptap binary when it is silent for too long (default 900 s)
- FIX: "slow run" handling no longer raises an exception (`truncate()` on a pipe)
- Add-on is built locally from source (taptap pinned to litinoveweedle/taptap 71ec0ff)
- `MAX_ERROR` set to 0 (unlimited recoverable retries)
