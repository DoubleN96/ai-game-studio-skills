# Our failures

They are from our own RPG in development. For each one: what you see, why it happens, how it is fixed. The pictures are ours and are not under the MIT licence.

**The most useful lesson.** Our programs checked palette, border and feet. All green. Then somebody looked closely, and fifteen characters that were already in the game had to be repaired. No program was looking for a blue mouth.

## The body

### Blue and green mouths

![Two neighbours, before and after: a blue mouth and an olive one, then dark red](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-mouths.webp?raw=true)

- **Why:** the program that opened the mouth took the darkest tone on the sheet. In these two, that tone was in the clothes. In all, there were three.
- **Fix:** a fixed colour for mouths. Three pixels for each face.
- **Rule:** never choose the colour of a body part by its position in a palette.

### An arm cut with a ruler

![A portrait before and after: the sleeve ends in a straight line, then it closes with a curve](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-elbow.webp?raw=true)

- **What you see:** look at the edge of the sleeve on the right. It is a straight vertical line.
- **Why:** the sheet ended there.
- **Fix:** close the arm with a curve and an outline. Ask for more room next time.

### Hands without a thumb

![Two hands on a rope: before, equal flat fingers; after, thumb, wrist and cloth](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-hands.webp?raw=true)

- **What you see:** on the left, five equal sausages. They touch the rope but do not hold it.
- **Fix:** ask for thumb on top, wrist, tendons and cloth. Say what the hand is doing.

### The mole that changes cheek

![Six portraits of the same woman: the mole is on one side in three and on the other side in the other three](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-mole.webp?raw=true)

- **What you see:** she turns her head, and the mole does not stay with her. In the last one it is also made of half pixels.
- **Why:** we wrote "her left eye", and the generator understood the left of the picture, but not always.
- **Fix:** say the side of the picture, and compare all the portraits together. **We found this one while we wrote this page, in the delivered sheets of 23 December. It is not fixed there.**

### Others, without a picture

- **Arms like planks:** elbows out, hands loose in front of the hip.
- **A hand separated from the handle:** two rows of outline between them. Paint them as skin.
- **Two saws at once,** on the back and in the hand: one for each drawing, and a gesture to take it out.
- **An olive edge:** what is left of the green background. Clean it, except on somebody who wears green.
- **A portrait that is another person:** six neighbours. The newest figure won, and we redrew the rest.

## The shape

### The ring of rope that became an arm

![The sheet for the judges: phone, grey, black shapes and real size](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-judges-sheet.webp?raw=true)

- **What you see:** in colour, our bell-ringer carries a big ring of rope. In black only half of it is left, and it looks like an arm on the hip. The cook was drawn as a pot with two handles, and in black she has no handles.
- **Why:** the ring hangs in front of the dress, and the jacket fills the gap between arm and waist.
- **What the program said:** no pair is over our limit. A number does not see that the best idea was lost.
- **Fix:** move the ring out to one side, and open the arms. **Not done.**

## The place

### A field that fills the screen

![Before: dry wheat to the top edge](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-path-before.webp?raw=true)
![After: sky, houses far away and layers](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-path-after.webp?raw=true)

- **Why:** the camera looked too far down, and there was nothing after the wheat.
- **Fix:** camera at 18 degrees on the roads, and far layers. Here the character separates a little **less** than before: we won a horizon, not contrast.

### Earth on earth

![Before: red earth, red plants, red enemy](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-valley-before.webp?raw=true)
![After: cherry trees, green and mauve](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-valley-after.webp?raw=true)

- **Why:** a palette with no plan. All the colours were the colour of the ground.
- **Fix:** four colours and an accent, chosen for what happens there. The camera also went down, from 30 to 18 degrees. With a box of the same size, moved with the heroine (`435,205,60,125` before and `435,235,60,125` after), the difference of light went from 10.9 to 14.9, and the one of colour, from 3.1 to 11.9. Take it as a hint: a few pixels to one side, the first number goes from 4 to 13.
- **Still wrong:** the white cloud. It is a character, but it is the lightest patch, it covers the creature behind it, and the eye goes to it before the heroine

### Neighbours who wear the colour of the lead

![The four leads in the square, with neighbours in blue and green behind them](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-cast-after.webp?raw=true)

- **What you see:** our rule keeps blue for the bell-ringer and green for the old man. Behind them there is a woman in blue and two with green. The leads have an almost black outline and the neighbours almost none: they look like two games.
- **Fix:** other clothes and the same outline for the neighbours. **Not done.**

### Roofs over the character

![Upright phone: roofs cover the street, and the character is seen through a hole of dots](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-roofs.webp?raw=true)

- **Why:** the map was made for a wide screen. Upright, the houses in front eat the street.
- **What does not fix it:** the hole of dots. It tells you where she is, not where she can go.
- **Fix:** lower the houses in front, or open the street. The picture is from 27 December and may be old.

## Light

### The fight at sunset

![A blow at sunset: the blue dress is as dark as the field](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-hit.webp?raw=true)

- **What you see:** you find her because she is blue. In grey, she is part of the field.
- **What the program said:** difference of light 10.4, under our limit of 12.
- **Fix:** a lighter ground behind her, or a line of light on her edge. **Not done.**
- **Also wrong, and a reviewer saw it before us:** the head of the mallet is on the ground, and the sparks are much higher, on the body of the creature. The weapon does not touch where it shines. The flash also covers her arm and the creature's face. The centre of the sparks goes at the head of the mallet. **Not done.**

### Night

![The same valley at night, with a fire](https://github.com/DoubleN96/ai-game-studio-skills/blob/main/docs/img/jrpg-valley-night.webp?raw=true)

- The fire says where to look. But the difference of light is about 7 (`--figure 432,238,60,104`), and with other boxes around her it goes from 2 to 11: always under our limit of 12. The mood is right and the reading is not.

## Movement and publishing

- **Walks that change size and foot:** they came straight from the generator. One fixed trunk, and legs moved by code.
- **Always the same leg:** both had the same tone. The far one is darker.
- **The pain that arrives late:** it has to start on the same drawing as the contact.
- **Feet that slide:** still there. We need drawings for running.
- **Old drawings with new code:** a phone kept the old sheets. Now the folder has a mark made from its content in its name.
- **A black line in the sky:** a real graphics card showed it, and our browser without a card did not.
