# nectr

## 0.5.0

### Minor Changes

- 33cb906: Running `nectr` by itself opens a full-screen app with Home, Clean, Files, Apps and Leftovers. Its mosquito fills up with what is ready to clean. `nectr analyze` opens it on Files.
- 33cb906: Commands that take a while show what they are doing, how much they have measured and for how long. Piped and JSON output stays the same.

## 0.4.0

First tracked version.

- `scan`, `analyze`, `clean`, `uninstall`, `leftovers`, `undo`, `status`, `keep` and `completions`
- Browser and web-app caches, skipping any app with a file open
- Files of apps that are gone, moved only when named
