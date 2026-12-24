nectr is a macOS command-line tool written in Blood. Source and tests are in `src/`.

- Run `blood guide` for syntax and `blood guide std` for signatures. Run `blood check` and `blood test` after edits.
- Code that scans takes only `Look`, which can't change files. Everything that moves a file goes through `move_to_trash` in `src/trash.blood`, which checks each path itself. Keep it that way, and add a test for any new path it may accept.
- Never try `--apply` on a real home folder. Set `HOME` to an empty temporary folder, as `scripts/smoke.sh` does.
- Rules for what to clean are written from how macOS and apps store files. Don't copy them from other cleaners.
- A change to the program needs a changeset: `pnpm changeset`.
- The full-screen app is `src/app.blood` (state and keys), `src/screens.blood` (drawing), `src/paint.blood` (colours and shapes), `src/mosquito.blood` (the mascot, made by `scripts/draw-mosquito.py`) and `src/jobs.blood` (work in the background). Drawing never touches the disk. A move needs a `Dialog` and the `y` key, and `carry_out` plans again before moving.
