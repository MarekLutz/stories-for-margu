# Stories for Margu

Norse myths for Margu, told by Marek and Lubi. A small web page with a
"Who is this?" door, picture tiles and a big friendly player.

## Add a new story

1. Export the recording as MP3 (mono, 64 to 96 kbps is plenty) and put it in `audio/`,
   e.g. `audio/01-thors-stolen-hammer.mp3`.
2. In `episodes.js`, give the matching entry a `file` and an `added` date,
   or add a new entry:

   ```js
   { title: "Thor's Stolen Hammer", art: "art/thor.svg", color: "#a83a2c",
     file: "audio/01-thors-stolen-hammer.mp3", added: "2026-12-24" },
   ```

Entries with no `file` show as "coming soon". New stories get a NEW! badge
for three weeks or until she has listened to them. Finished stories get a star.

## Add a question to the door

Add an entry to `GATE_QUESTIONS` in `episodes.js`: a picture and three
answers, one with `right: true`.
