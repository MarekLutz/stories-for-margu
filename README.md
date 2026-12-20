# Stories for Margu

Norse myths for Margu, told by Marek and Lubi. A small web page with a
"Who is this?" door, picture tiles and a big friendly player.

## Add a new story

Each story can have an English and a Slovak recording, each with a read-along
transcript that lights up line by line.

1. Put the script in `scripts/`, one spoken line per line as `WHO: text`
   (e.g. `scripts/thor-1.en.txt`). Lines that are only a sound cue, like
   `(soft wind)`, are skipped. Keep the EN and SK scripts line-for-line in step,
   so the "both languages" view can pair them.
2. Export each recording as MP3 (mono, 64 to 96 kbps is plenty) into `audio/`,
   e.g. `audio/thor-1.en.mp3`. Leave a short breath between lines.
3. Make the transcript:

   ```
   python3 tools/align.py audio/thor-1.en.mp3 scripts/thor-1.en.txt transcripts/thor-1.en.json
   ```

   It finds the pauses in the recording and fits the script lines between them,
   then prints each line's start time so you can check it.
4. In `episodes.js`, add the files to the episode:

   ```js
   audio:      { en: "audio/thor-1.en.mp3", sk: "audio/thor-1.sk.mp3" },
   transcript: { en: "transcripts/thor-1.en.json", sk: "transcripts/thor-1.sk.json" },
   added: "2026-12-24"
   ```

An episode with no audio shows as "coming soon". An episode with only one
language shows "English only" or "Slovak only" in the other language. New
stories get a NEW! badge for three weeks or until she has listened.

`tools/demo_tts.py` makes a robot-voice version of a script with exact timings,
only for testing the read-along (needs `espeak-ng`).

## In the player

- EN / SK at the top switches language, even mid-story: it jumps to the same line
  in the other recording.
- **Aa** shows or hides the words. Tap any line to jump there.
- **EN SK** shows the other language under each line, for learning.

## Add a question to the door

Add an entry to `GATE_QUESTIONS` in `episodes.js`: a picture and three
answers, one with `right: true`.
