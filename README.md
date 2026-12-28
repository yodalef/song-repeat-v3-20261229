# The Song on Repeat

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/yodalef/song-repeat-v3-20261229/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/yodalef/song-repeat-v3-20261229/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

## Entry

> Talking Heads' 'This Must Be the Place (Naive Melody)' loops through bakery closing; I restart it as the mop bucket fills, singing the 3:14 harmony nobody hears.

This entry is 161 characters, comfortably inside the 200-character limit, and it is kept to a single line.

## Why this song, and why this detail

Some songs on repeat are about chasing a feeling. This one is about keeping company with a room after everyone else has gone home. The bakery at closing time has its own small choreography: trays stacked, counters wiped, the till counted, chairs up, and finally the mop. Putting "This Must Be the Place (Naive Melody)" on loop turns that choreography into something gentler than a checklist. The song is warm without being loud, steady without being mechanical, and its title quietly fits a place you return to shift after shift until it starts to feel like yours.

The detail I wanted to keep was not just the looping, but the restart ritual tied to a concrete moment in the shift. Waiting for the mop bucket to fill is dead time — too short to start anything else, long enough to notice you are tired. Restarting the song right then gives that pause a purpose. It marks the last stretch of work, the way other people might make tea before the final task or change into different shoes for the walk home. A small, repeatable gesture like that is often the real reason a song stays on repeat: it becomes attached to a place in the day, and pressing play again is how you step into that place.

The harmony at 3:14 is the private part. Anyone can say they love a song; singing a harmony line nobody hears says something more specific. It means the song has been played enough times that the background parts have moved into the foreground, and that the pleasure is no longer about novelty at all. It is about knowing exactly what comes next and still wanting it to come. In an empty bakery, with the shutters down and the floor still wet, that unheard harmony is a little performance for no audience, which is perhaps the most honest kind of listening there is.

I also liked the contrast between the song's tenderness and the plainness of the setting. There is nothing glamorous about a mop bucket. That is the point. The songs we repeat most are rarely reserved for special occasions; they leak into ordinary work and make it bearable, then memorable. Years later, the smell of warm bread cooling or the sound of water hitting a plastic bucket could bring the whole melody back, not because the moment was important, but because it happened so many times in exactly the same way.

Keeping the entry compact meant choosing only three anchors: the named song, the closing shift with its bucket-filling restart, and the unheard harmony at a specific timestamp. Each one does a different job. The title identifies the song precisely, including the parenthetical that fans recognise. The bakery gives the loop a setting and a reason to restart rather than simply letting it play through. The timestamp proves familiarity in a way a general claim about loving the track never could. Together they sketch a whole routine in one sentence, and the routine is what makes the repetition believable.

## How it works

`main.py` holds the entry as a single string constant. Before writing anything, it checks that the text is no longer than 200 characters and contains no newline, so the one-line requirement is enforced by the code itself rather than by good intentions. It then writes the entry, followed by a trailing newline, to `entry.txt` inside the directory named by the `OUTPUT_DIR` environment variable. When `OUTPUT_DIR` is not set, it defaults to `/output`, matching the expected output location. The script also prints the entry and its character count, which makes a quick manual run easy to verify at a glance.

## Running it

```bash
python3 main.py
```

That writes to `/output/entry.txt` by default. To write somewhere else for testing:

```bash
OUTPUT_DIR=./tmp-out python3 main.py
cat tmp-out/entry.txt
```

No third-party packages are needed; the script uses only the Python standard library.
