# Left Luggage

A 20-minute action RPG, invented for [tutorial 10](../../docs/en/10-from-idea-to-scene.md). It is a plan. Nobody has built it, played it or judged it. **It tells its own twist.**

The headings "Scenes", "Twists", "Clues" and "Facts" and their columns stay in English: [check_story.py](../../claude-code/skills/game-story/scripts/check_story.py) reads them.

## Promise

- **Small idea:** a station where you can leave your tiredness at the left luggage office.
- **For the player:** you feel light all day, and then you find out who paid for it.
- **Rule, what we see from the start:** you hand in your tiredness, somebody signs the ticket, and you leave light.
- **Cost, hidden until s5:** the tiredness does not disappear. Whoever signs, sleeps it.
- **What everybody says:** "It goes to the back."
- **What is true, and in sight:** every ticket is signed "B.". People read "Baggage". It is Bruno.

## Twist candidates

| Candidate | We believed | It is | Who do we feel differently about? | What changes in play | Decision |
|---|---|---|---|---|---|
| A. The thing in the back | The back room is a store | A creature eats the tiredness | Nobody. We did not know the creature | One more boss | No: it is only a fact |
| B. The station mistress sells it | Odile is strict and fair | She sells sleep to rich people | Odile, a little | A new enemy | No: it needs a second rule, about buying sleep |
| C. He signs for all of it | Grandfather is lazy | He has slept for the whole valley for nineteen years | Bruno, and Nela too, who used the counter every day | The free rest is over | **Yes** |

## Characters

| Who | Wants | Hides | When there is a problem, they | Never |
|---|---|---|---|---|
| NELA, 19, works at the counter | Friday's train and a job in the city | She wrote "Relatives: none" on the form | count, and give out tasks | admits that she is ashamed |
| BRUNO, 71, night porter, her grandfather | Nela on that train, and rested | He signs every ticket | ask about you, and tidy something that was tidy | says that he is tired |
| ODILE, 58, station mistress | Trains on time, with crews who have slept | She knows who signs | read the rule aloud, and look at the clock | says a name when she can say a job |

## Scenes

| id | who | wants | obstacle | because | ends with | learns | uses |
|---|---|---|---|---|---|---|---|
| s1_noon | NELA | to empty the queue before the noon train | eleven people, and the only porter is asleep with his cap on his face | - | she does it alone, and hands in her own tiredness | - | ODILE: f1 |
| s2_small_print | NELA | Friday off | ODILE wants every unclaimed bag off the platform first | so: she did it alone, and thinks she has earned it | a deal: clear the platform and Friday is hers | NELA: f2 | ODILE: f2 |
| s3_the_form | NELA | to post the city's form tonight | BRUNO wants to read it | so: with Friday free, she can answer the city | he saw the box, and praises her handwriting | BRUNO: f3 | NELA: f3 |
| s4_unclaimed | NELA | the last bag off the platform | it does not fight: it holds out its label and leans on her | but: the last bag will not go | it gives up on her and slides under the door of the back room. The snoring stops | - | - |
| s5_back_room | NELA | to wake BRUNO | nineteen years of tickets, and he will not wake | so: the snoring stopped | she has the pen | NELA: f1 | BRUNO: f1, ODILE: f2, NELA: f2 |
| s6_half_past | NELA | the crew on their train, with nobody signing for all of it | ODILE, the clock, and a counter that no longer gives anything for free | so: the pen is hers | everybody takes a little, and everybody is slower | - | NELA: f1, NELA: f2 |
| s7_friday | BRUNO | to put NELA on the train | she has fallen asleep on the bench | but: she took more than her part | he lets it go, puts his cap on her face and stands by her suitcase | - | BRUNO: f3 |

## Twists

| id | scene | believes | truth |
|---|---|---|---|
| t1 | s5_back_room | Bruno sleeps because he is lazy | he sleeps what the others hand in |

## Clues

| id | twist | scene | clue | innocent reason | channel | path | payoff |
|---|---|---|---|---|---|---|---|
| c1 | t1 | s1_noon | every ticket is signed "B." | the sign on the office says Baggage | image | yes | s5_back_room |
| c2 | t1 | s1_noon | each time you rest at the counter, the glass of the back room mists over | the old man snores | play | yes | s5_back_room |
| c3 | t1 | s3_the_form | Bruno repeats "a whole week", and looks at the queue | he admires a big man | talk | yes | s5_back_room |
| c4 | - | s2_small_print | the back of the ticket: whoever signs takes delivery | small print, and Odile loves small print | object | yes | s6_half_past |
| c5 | - | s3_the_form | he is the only one who asks "Did you sleep?" | grandfathers ask that | talk | yes | s5_back_room |
| c6 | - | s1_noon | Bruno's cap on his face | he does not want the light | image | yes | s7_friday |

## Facts

| id | fact | known by |
|---|---|---|
| f1 | Bruno signs the tickets and sleeps the tiredness | BRUNO, ODILE |
| f2 | Whoever signs takes delivery | BRUNO, ODILE |
| f3 | Nela wrote that she has no relatives | NELA |

## The fight that tells something

- **What it wants:** the last unclaimed bag wants somebody to sign for it. It does not want to win.
- **The rule that shows it:** it never hits. It holds out its label, and whoever stands still gets slower. Each blow makes it smaller, and so better at slipping away.
- **Half way:** it stops looking at Nela and goes for the door of the back room. We think it wants to get out.
- **Afterwards:** it is in. We won, and we have just handed it to him.
- **Test:** change it for a wolf. The end of the fight makes no sense, so the fight tells something.

## Music

Nela's tune has five notes and stops before the end. In s3, muted piano. In s4 the bass plays it, slower at each blow. In s5 there is none until she closes her hand on the pen: then five notes and, for the first time, the ending. The name on the oldest ticket tells the same without sound.
