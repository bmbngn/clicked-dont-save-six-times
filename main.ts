// Entrypoint for the kit: writes the judged bug-report
// subject line to /output/entry.txt (gate: 1..200 chars).
//
// v2 angle, replacing v1 ("Clicked 'Don't Save' six times;
// document still won't save", 0.485): the old line was a
// stock dialog joke and the blunder needed a beat of
// thought. The new line is a measured, specific mistake
// any reader gets in one breath - a counted number of
// family photos, a real button everyone has seen, and the
// turn saved for the last few words: the reporter aimed
// "Remove background" at the one person standing in front
// of it, then filed a bug about where Grandma went.
import { mkdirSync, writeFileSync } from 'node:fs';

const LINE =
  "Photo app removed Grandma from 38 family photos after I tapped 'Remove background' while she was standing in front of it";

// Checked against the brief: subject line of a bug report,
// reporter unmistakably to blame from the line alone, laugh
// from the situation (not a tech in-joke), concrete fresh
// detail (38 photos, a named button), no setup sentence.
mkdirSync('/output', { recursive: true });
writeFileSync('/output/entry.txt', LINE + '\n');
