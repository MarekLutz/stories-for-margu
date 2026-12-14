// ============================================================
//  STORIES FOR MARGU — the list of episodes and gate questions
//  To add an episode: put the MP3 in the audio/ folder and add
//  one entry to EPISODES below. Newest last.
//  An entry with no "file" shows as a "coming soon" tile.
// ============================================================

window.EPISODES = [
  { title: "Meet the Gods", subtitle: "The great tree and who lives there", art: "art/tree.svg", color: "#1f6f50" },
  {
    title: "Test sound",
    subtitle: "Just checking the speakers",
    art: "art/tree.svg",
    color: "#1f6f50",
    file: "audio/00-test-chime.mp3",
    added: "2026-12-12"
  },
  { title: "Thor's Stolen Hammer", subtitle: "Part 1: The hammer is gone!", art: "art/thor.svg", color: "#a83a2c" },
  { title: "Thor's Stolen Hammer", subtitle: "Part 2: Thor's wedding", art: "art/thor.svg", color: "#c0612b" },
  { title: "Loki and the Dwarves' Gifts", art: "art/loki.svg", color: "#1e6b45" },
  { title: "Odin and the Well of Wisdom", art: "art/odin.svg", color: "#2c4a8a" },
  { title: "The Wolf and the Magic Ribbon", art: "art/wolf.svg", color: "#4f5d73" }
];

// The "Who is this?" door. One is picked at random each visit.
// Exactly one answer has right: true.
window.GATE_QUESTIONS = [
  { art: "art/thor.svg",  answers: [ { name: "Zeus" }, { name: "Thor", right: true }, { name: "Loki" } ] },
  { art: "art/odin.svg",  answers: [ { name: "Odin", right: true }, { name: "Santa" }, { name: "Thor" } ] },
  { art: "art/loki.svg",  answers: [ { name: "Thor" }, { name: "Odin" }, { name: "Loki", right: true } ] },
  { art: "art/zeus.svg",  answers: [ { name: "Zeus", right: true }, { name: "Odin" }, { name: "Loki" } ] },
  { art: "art/cat.svg",   answers: [ { name: "A wolf" }, { name: "Matcha the cat", right: true }, { name: "Thor" } ] }
];
