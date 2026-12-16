# Daily Niko's Diary episode — runbook for the scheduled task

Owner: Олжас (speaks Russian, no English). Channel: Niko's Diary (@nikosdiary123).
Goal of each run: make the NEXT day (LAST_DAY + 1), upload it through GitHub → vidIQ and schedule it
**public at 20:00 Asia/Almaty (15:00 UTC) the same day**. The owner has given standing approval for this
daily publication — no need to ask before publishing *if every check below passed*.
**If anything fails or looks wrong: do NOT publish. Send the owner a short message in Russian
saying what broke (and push the partial work to a branch if useful).**

## 0. Setup (≈2 min)
1. Repos: `niko-videos` (public, this repo) and `niko-keys` (PRIVATE). Attach both with add_repo
   (niko-videos with push access) and clone with `--depth 1`.
2. `umask 077; cp /home/claude/niko-keys/lumean_key ~/.lumean_key` — never print it, never commit it here.
3. `bash /home/claude/niko-videos/setup.sh` → creates `/home/claude/work` with the engine.
4. `N = $(cat LAST_DAY) + 1`; `echo N > /home/claude/work/day.txt`.
5. Read `story.md` (cast, story so far, facts already used) and `engine/script_day10_example.py`
   + `episodes/day11/script.py` (examples of the script format).
   If the skill `nikos-diary-series` is available, load it too.

## 1. Write the episode (in /home/claude/work)
**If `episodes/day{N}/script.py` already exists (prepared in advance), use it:** copy it to /home/claude/work/script.py
(and `episodes/day{N}/thumb.py` to /home/claude/work/thumb.py); `engine/extra{N}.py` is already in the work dir. Skip to the stills check.

- `extra{N}.py`: new backgrounds (`engine.BGS`), fx kinds (wrap `scenes2.do_fx`), cards (`CARDS`):
  `title{N}` (copy c_title11 pattern: "DAY N" + episode name), 3–4 fact cards, `question{N}`.
  Copy the structure of `engine/extra11.py`. New places every episode (4–6 locations).
- `script.py`: `LINES = [S(text, BASE(...), **spec), ...]` and `MUSIC = [(None, "Night Attack"), ("first words of a line", "Hidden Truth"), ...]`
  (tracks: Night Attack, Hidden Truth, Dark Hallway, Horror Mytery, Horror Suspense).
  Rules: see story.md "Format" — NO "My name is Niko" intro, NO team recap; start inside the problem, problem → escape → problem every ~3 s, organized into 4–5 DOPAMINE LOOPS (stakes → main question → twist → new hook; loop plan as a comment at the top of script.py — see story.md "Format"). ≈1300 words. Last two lines: `card="question{N}"`, then
  `S("Subscribe to Niko's Diary and turn on notifications.", card="sub7")`.
- Fact-check each fact with WebSearch; keep 1 source URL per fact for the description.
- `python3 make_day.py stills` → look at `sheet*.jpg` (Read them) and fix overlaps / missing characters.
  It prints the estimated total: it must be ≥ 560 s, otherwise add action lines first.

## 2. Voice + render (≈40–60 min)
- `python3 make_day.py voice` (Lumean, Bryan, speed 1.2; Lumean allows only 1 order at a time, ~10–15 s per line).
  Exit code 3 = too short → add lines, voice only the missing ones, run again.
- `python3 make_day.py render` → `final.mp4` (< 95 MB, ≥ 9:00) + `qa_sheet*.jpg`. Read the QA sheets.
  Any non-zero exit = broken → stop, message the owner.

## 3. Thumbnail (cinematic, different every day)
- Copy `engine/thumb_template.py` to `/home/claude/work/thumb.py` and change the COMPOSITION every day
  (zombie face at a window / hand through a tent / eyes in fog / horde behind a fence / etc.).
  Keep: shaded close-up zombie, glowing red eyes + bloom, Niko scared with rim light, 2–3 big words,
  red "DAY N" badge, grade + vignette + grain. It must not look like a simple flat drawing.
- Save `thumb.jpg` 1280x720, JPEG quality 88 (< 2 MB). Read it to check.

## 4. Commit and push
```
D=/home/claude/niko-videos/episodes/day$N; mkdir -p $D
cp /home/claude/work/final.mp4 $D/video.mp4; cp /home/claude/work/thumb.jpg $D/thumb.jpg
cp /home/claude/work/script.py $D/script.py; cp /home/claude/work/thumb.py $D/thumb.py
cp /home/claude/work/extra$N.py /home/claude/niko-videos/engine/extra$N.py
# keep the repo light: delete the previous episode's video.mp4 (scripts/thumbs stay)
git rm -q --ignore-unmatch episodes/day$((N-1))/video.mp4
echo $N > LAST_DAY   # and add the Day N summary + facts to story.md
git add -A && git commit -m "Day $N" && git -c push.negotiate=true push origin main
```
Raw URLs: `https://raw.githubusercontent.com/olzhaskussaiynov-hash/niko-videos/main/episodes/day$N/video.mp4` (and thumb.jpg).

## 5. Upload + schedule via vidIQ
1. `vidiq_video_upload(url=<raw video url>, title="Niko's Diary Day N")` → uploadId (poll with uploadId until ready).
2. `vidiq_upload_image(image=<raw thumb url>)` → imageId.
3. `vidiq_social_account_list(platform=YOUTUBE)` → platformAccountId of @nikosdiary123 (UC3C-W5iHC9WhEtrLLfg9sNw).
4. `vidiq_social_post_draft_create`: one YOUTUBE destination, `title` (≤100 chars,
   "Day N of the Zombie Apocalypse: <hook> | Niko's Diary"), `text` = description, `tags` (≤30),
   `privacyStatus: "public"`, `publishAt: "<today>T20:00:00+05:00"`, `categoryId: 1` (Film & Animation),
   `thumbnailImageId`, media = [{type: video, id: uploadId}].
   If it is already past ~19:30 Almaty, use the next free half hour instead and say so.
5. If the draft is `ready`, `vidiq_social_post_publish(postId, revision)`; then `vidiq_social_post_status`.
   Not ready / refused → do not retry blindly; message the owner.

Description template:
```
<2–3 sentence hook of the episode>

Real facts in this episode:
• fact 1
• fact 2
• fact 3

📚 Sources:
<url per fact>

🔔 Subscribe to Niko's Diary and turn on notifications!

#zombieapocalypse #nikosdiary #survival #animation #cartoon
```
Tags: zombie apocalypse, zombie survival, niko's diary, survival story, animated story, cartoon, stickman,
day N, zombie cartoon, survival tips, + 3–5 episode-specific tags.
YouTube "altered or synthetic content" = No (cartoon).

## 6. Report to the owner (in Russian)
One short message: Day N is scheduled for 20:00, the title with a Russian translation, the question at the end,
and the vidIQ post status. On any failure: what failed and that nothing was published.

## 2026-12-16 — NEW HARD RULES (owner): MORE ZOMBIES, MORE CHASES
Views fell to 0 (Days 12–20). Analysis: 42% of viewers leave in the first 17 s, "Day N" titles scare off new viewers, and the story drifted away from zombies (labs, dams, tunnels, talking). From now on:
- **This is a zombie apocalypse: the whole city turned into zombies. Zombies in EVERY scene/location** (streets, rooftops, stairs, cars, windows) — hordes, not single ones.
- **The core of every episode = escaping THROUGH zombies: chases, hordes, narrow escapes.** A new zombie threat every 20–40 seconds. No long sneaking-through-pipes/talking/planning scenes; max 2 lines of talk in a row, then zombies again.
- **First 15 seconds = the biggest zombie moment of the episode** (flash-forward: "In 5 minutes, 200 zombies will…"), then ONE line of who/what, then action. Never start with quiet context.
- **Every episode must be understandable for a stranger**: one short sentence of situation woven into the action (who we are + what we want), no recap block.
- **Title WITHOUT "Day N" at the start** — a standalone zombie hook first, e.g. "I Led 300 Zombies Into a Trap | Niko's Diary Day 22". Day number only at the end of the title, small badge on the thumbnail, and in the description.
- **Thumbnail: a huge scary zombie face/horde ALWAYS** (Day 11 style: shaded zombie close-up, glowing red eyes, teeth) + Niko scared + 2–3 words.
- Facts (3–4) stay, but each one must be about surviving zombies/chases (running, hiding, climbing, cars, fire, noise), shown during action.
- Keep the plot thread (Tommy, Kane, Biscuit) but move it forward THROUGH zombie action.
- Also cut 2–3 vertical Shorts (≤45 s, the best chase moments) from each episode when there is time.
