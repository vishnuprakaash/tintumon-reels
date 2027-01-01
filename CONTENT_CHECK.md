# Content check (Vishnu, 2026-12-31; quality filters added 2027-01-01): every reel passes this before any voice or picture is made

## 1. Idea gate: one "no" and the idea is dropped or rewritten
1. **Punchline:** one clear last line lands the laugh. It is Kunjappi's, and nothing explains it afterwards.
2. **Guess test:** with the last line hidden, the judge writes the 3 endings a viewer would expect. If the real ending is one of them, the idea fails.
3. **One step:** a first-time viewer who has never heard of Kunjappi gets it at one listen. No second fact to remember, no wordplay that needs thought.
4. **Target:** the laugh is clearly on one thing, the adult's own careless rule or boast. Affectionate, never mean: no mocking religion, caste, gender, disability, body or poverty, and Kunjappi stays clever, never foolish.
5. **No stock jokes:** not a known forward, old joke, film scene or anyone's script. An everyday subject is fine; the same joke with the same ending is not.
6. **Real observation:** it shows something true about Malayali homes or schools, the trouble grows at least twice, and the ending has a second layer, such as the adult's own words coming back.
7. **Logic:** people know only what they could know; objects, places and times make sense.
8. **Not a repeat:** compared with `reels/joke-log.md`, both the situation and the trick are new.
9. **Family friendly,** 30 to 60 seconds, everyday spoken Malayalam, no greeting, no "like/share" ask. Banned subjects stay banned. Touchy but allowed ones (couples quarrelling, marks and scolding, money) never twice in a row.
10. **Style (`in_style`):** the joke clearly runs on at least one of these four engines. We borrow the type of humour only: original jokes, Kunjappi in the lead, and never those characters' names, looks or stories.
   - **Tintumon:** a cheeky child's answer that makes sense; the adult's own words or home truths come back at them.
   - **Suppandi:** an order is obeyed word for word, and the careless order is what looks foolish.
   - **Shikari Shambhu:** big talk, small courage. Someone famous for bravery or skill (Achan suits this) is secretly scared or lazy, runs, and becomes the hero by accident. Kunjappi sees the truth and says it last. Visual: chases, hiding, near misses. Animals are never hurt.
   - **Confident silly logic** (the engine of old Sardarji jokes): someone reasons step by step, completely sure, to an absurd answer. Usually Achan, with Kunjappi topping it; if it is Kunjappi, his logic must oddly make sense, so he stays clever. Only the reasoning is funny. Never a Sikh character, turban, accent or the word Sardarji, and never any community as the butt.
11. **Theme and place:** Kunjappi's life in Kerala, covering all of life over time. Themes: childhood; parenthood; husband, wife and child; friendship; school life; public life (bus, shop, neighbours, offices, weddings, festivals); grandparents and relatives. The competing scripts use at least 2 different themes. No theme twice in a row, and not more than 2 of any 5 reels set only in the living room. When two scripts pass, prefer the theme used least.

## 2. Comedy score out of 25 (1 to 5 each)
Surprise, Punch, Freshness, Relatability, Simplicity. **Build only if Surprise, Punch and Relatability are each 4 or more, and the total is 20 or more.**
5 is exceptional, 4 makes people laugh aloud, 3 is a smile.

## 3. Viral rating, 1 to 10 (weight)
| What | Weight | 9-10 looks like |
|---|---|---|
| Hook | 2 | The first 3 seconds set up a problem or rule you want to see broken |
| Laughs | 2 | A laugh about every 8 seconds, each bigger than the last |
| Shareable | 3 | You know at once whom to send it to |
| Talk starter | 2 | People will tell their own version in the comments |
| Visual | 1 | Something funny to watch, still clear with sound off |

**Pass: 8.0 or more, nothing below 7.**

## 4. How it is run
- At least 3 scripts compete. `check_content.py` does the guess test blind first, compares the guesses with the real ending in a separate step, then Gemini scores in shuffled order without knowing Claude's favourite. Claude judges too, by the same rules, and the stricter verdict counts. Always read the three guesses yourself: Gemini is lenient about what counts as the same ending.
- A script that misses is improved on its weakest point and scored again, twice at most, then dropped.
- **If nothing passes, no reel is made that day. Say so and show the best score; never force one.**
- Scores are a judgement, not a promise of views. Once reels are live, compare them with real shares and watch time and adjust.

## 5. Script and audio checks
- **Script audit before spending voice quota:** read every line aloud in the head; natural speech, right speaker, about 10 lines or fewer, nothing missing.
- **Pace:** every voice note asks for a brisk, natural pace without long pauses. Comic pauses are added in the edit, where they can be tuned.
- **Sounds:** write "Hmm" or "ഹും", never "Hmmmm" or stretched letters, which the voice may spell out.
- **Transcript and speaker check:** `engine/check_speech.py <id>` compares each recording with its script and checks that the character has its own fixed voice and usual pitch. Look at every flagged line; the recogniser misspells Malayalam, so retake only what is really wrong.
