// ============================================================
//  STORIES FOR MARGU — the list of episodes and door questions
//
//  Each episode can have an English (en) and a Slovak (sk) version.
//  For each language give the audio file and, if you have one,
//  the read-along transcript (made with tools/align.py).
//  An episode with no audio at all shows as a "coming soon" tile.
//  "added" is the date it went up; new ones get a NEW! badge.
// ============================================================

window.EPISODES = [
  {
    id: "intro",
    title:    { en: "Meet the Gods", sk: "Zoznám sa s bohmi" },
    subtitle: { en: "The great tree and who lives there", sk: "Veľký strom a kto na ňom býva" },
    art: "art/tree.svg", color: "#1f6f50"
  },
  {
    id: "demo-intro",
    title:    { en: "Read-along test", sk: "Skúška čítania" },
    subtitle: { en: "Robot voices, just for testing", sk: "Robotické hlasy, len na skúšku" },
    art: "art/tree.svg", color: "#3d6b8a",
    audio:      { en: "audio/demo-intro.en.mp3", sk: "audio/demo-intro.sk.mp3" },
    transcript: { en: "transcripts/demo-intro.en.json", sk: "transcripts/demo-intro.sk.json" },
    added: "2026-12-20"
  },
  {
    id: "thor-1",
    title:    { en: "Thor's Stolen Hammer", sk: "Thorovo ukradnuté kladivo" },
    subtitle: { en: "Part 1: The hammer is gone!", sk: "1. časť: Kladivo zmizlo!" },
    art: "art/thor.svg", color: "#a83a2c"
  },
  {
    id: "thor-2",
    title:    { en: "Thor's Stolen Hammer", sk: "Thorovo ukradnuté kladivo" },
    subtitle: { en: "Part 2: Thor's wedding", sk: "2. časť: Thorova svadba" },
    art: "art/thor.svg", color: "#c0612b"
  },
  {
    id: "loki-gifts",
    title: { en: "Loki and the Dwarves' Gifts", sk: "Loki a dary trpaslíkov" },
    art: "art/loki.svg", color: "#1e6b45"
  },
  {
    id: "odin-well",
    title: { en: "Odin and the Well of Wisdom", sk: "Odin a studňa múdrosti" },
    art: "art/odin.svg", color: "#2c4a8a"
  },
  {
    id: "wolf-ribbon",
    title: { en: "The Wolf and the Magic Ribbon", sk: "Vlk a čarovná stužka" },
    art: "art/wolf.svg", color: "#4f5d73"
  }
];

// The "Who is this?" door. One is picked at random each visit.
// Exactly one answer has right: true.
window.GATE_QUESTIONS = [
  { art: "art/thor.svg", answers: [ { name: "Zeus" }, { name: "Thor", right: true }, { name: "Loki" } ] },
  { art: "art/odin.svg", answers: [ { name: "Odin", right: true }, { name: { en: "Santa", sk: "Mikuláš" } }, { name: "Thor" } ] },
  { art: "art/loki.svg", answers: [ { name: "Thor" }, { name: "Odin" }, { name: "Loki", right: true } ] },
  { art: "art/zeus.svg", answers: [ { name: "Zeus", right: true }, { name: "Odin" }, { name: "Loki" } ] },
  { art: "art/cat.svg",  answers: [ { name: { en: "A wolf", sk: "Vlk" } }, { name: { en: "Matcha the cat", sk: "Mačka Matcha" }, right: true }, { name: "Thor" } ] }
];
