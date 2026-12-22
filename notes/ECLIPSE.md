# Eclipse

[Ride a triangle](https://protonk.github.io/swirl/eclipse/) · [Call 42](https://protonk.github.io/swirl/eclipse/?call=42&seat=1) · [Call 84](https://protonk.github.io/swirl/eclipse/?call=84&seat=1) · [Take it away](../site/eclipse/index.html)

Watch the lowest wing. Its leftmost triangle starts at 4,863. The first two callers raise it to 9,367 and we ride up with it. Try changing seats by touching a triangle.

Stop at 42. Count the gold dots at the foot of the sky. There are seven and each holds 42 sights. Jump to 84. **None of the tables has moved. Where did all those lights come from?**

Choose **Freehand** at either stop to play the position. **Sky** gives it to the walking ant. In Eclipse the ant rides the table you picked. **Copy ride** keeps your seat and call, even the instant within a rise.

## How to hide a crowd

Take one of the [gliders](GLIDER.md) just before its two callers reach the table. Write the travellers as (b, a), (a, b), with a > b. The table is a + b. The two lights coincide because the [sky](../figures/ant-sky/freehand/README.md) uses the midpoint on the ruler.

Let R(i, p) be the number a fraction p of the way from Fibonacci number Fᵢ to Fᵢ₊₁. Choose a = R(m, p) and b = R(n, 1 − p). Their addresses add to m + n + 1 regardless of p.

| Tier | m | n | p | Midpoint |
| --- | ---: | ---: | --- | ---: |
| Lower | 19 | 13 | 1/8 through 7/8 | 16½ |
| Middle | 21 | 11 | 0/5 through 5/5 | 16½ |
| Upper | 25 | 19 | 0/8 through 7/8 | 22½ |

The lower intervals have lengths 2,584 and 144. The middle lengths are 6,765 and 55. The upper lengths are 46,368 and 2,584. The chosen divisions give integers and the fractions fit exactly on Freehand’s billionth ruler. Wrap the ruler around six sides. All 42 lights land at 4½.

Number the [triangles](../figures/eclipse/eclipse.js) in the order of that table, starting at zero. Start at triangle zero and visit every eighth triangle, wrapping at 21. The two slips of each triangle come together in the queue.

## A single rise

The first pair (359, 4504), (4504, 359) calls 4863 twice. The guests (4863, 4504) and (4504, 4863) make the table at 9367. The old table releases (4504, 359) and (359, 4504). Thus the opening alignment returns after the pair.

In the first 42 calls all 21 tables rise this way. The next 42 callers pass the old table numbers. This time they keep their new entries. After call 84 the first glider carries (4504, 4863), (4863, 4504). In each glider (a, b) has advanced to (a + b, a).

The [check](../figures/eclipse/check.cjs) replays all 504 calls through [Freehand](../site/freehand/field.js). It verifies that each meeting is with the intended table and all six advances preserve the order. The 505 positions travel through Freehand links.

## What reaches the eye

The eye is on the outer track at the ruler address of its table. During that table’s rise we take 128 equally spaced readings along the move, using the lights and joins just made. We take one reading after any other call. The film has 1,267 rows including the opening. Later readings lie above the current one.

We take the home hexagon and its six neighbours. The middle of the panorama faces inward. Each sight goes to one column at its angle around the horizon. We add the sights before converting counts to colour. The print leaves empty pixels black. Different screen widths can separate different rays.

Here is the first seat, with 294 sightings at every reading. The last column gives the walking ant’s 256-mark compass at eye zero for comparison.

| Call | Distinct computed bearings on the ride | Lit columns at width 390 | At 730 | At 1,920 | Walking ant’s occupied marks |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | 7 | 7 | 7 | 7 |
| 42 | 7 | 7 | 7 | 7 | 7 |
| 84 | 140 | 85 | 95 | 97 | 74 |

Why 140? At call 84 the lower and upper gliders with p = 3/8 carry (5150, 5473) and (92413, 98209), respectively, and their reversals. The first two addresses are 19⅜ and 19½. The second two are 25⅜ and 25½. Their midpoints still differ by exactly six. The check finds 20 positions on the home face and 140 distinct computed bearings before assigning columns.

**For the next player.** Can the two gliders six places apart still share a bearing after the next rise? Try [call 168](https://protonk.github.io/swirl/eclipse/?call=168&seat=1).
