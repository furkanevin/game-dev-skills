# Layout, scale and composition

The place as something to use and to look at, before any finish. All of this is settled with grey boxes.

Numbers marked **S** have a source in [the research](research/environment-craft.md). The others are starting values: try, measure, write down what worked.

## Start from the camera and the verb
Write down before drawing: camera type, height, field of view, how far it can move, smallest screen, what covers it (hands, UI, thumbs), what the player does here, how fast, and what a mistake costs.

| Camera | The place must | Usual failure |
|---|---|---|
| First person | Have clues at eye height and on the floor; doors wide enough for poor side vision | Snagging on frames, all detail below the view |
| Third person | Leave room for the camera, not just the body; carry targets above or beside the character | Camera in walls, target behind the head |
| Fixed views | Keep direction across cuts; show the exit in both views | Lost after a cut, view flickers at the border |
| From above | Show floor edges; low or cut-away fronts; tall things at the back | Roofs and lintels hide the goal |
| Side view | Show the next landing and its lower edge; background edges unlike platforms | Beam looks like a platform |
| Seated or table | Work from **every seat**; calm centre; occupied corners | Good from one chair only |
| Menu or shop | Keep a quiet field behind text; one hero position | Decoration competes with the choice |

A place is judged from where the player really is. A beautiful overview proves nothing.

## Size
Work in metres. Put a standing, a seated and the largest character in the scene **first**, then size things to hands, hips and eyes.

Real references: clear doorway 0.815 m, walking width 0.915 m, table top 0.71–0.865 m, bench 0.43–0.485 m, chair seat 0.45 m, stair rise 0.10–0.18 m with tread at least 0.28 m, city lane about 3 m (**S**, US rules and one product; other countries and ages differ).

Games enlarge **openings and gaps**, because cameras and controls are clumsier than bodies. One published comparison of engine example doors ranges from about 20% to 56% wider than a real one (**S**). Enlarge the space, not the objects hands touch: handles, plates, seats and cards keep the character's size.

Trial widths against a 0.90 m door: first person 0.90–1.20, third person 1.10–1.60, from above 1.00–1.30. Take the first one that works. Every enlargement costs closeness.

How big will it be on screen? `pixels = screenHeight × size / (2 × distance × tan(fov/2))`. On 720 px with a 60° view, a 2 m door is about 125 px at 10 m, and a 4 cm handle there is 2.5 px. If the deciding object is under roughly 12 px, change its silhouette, its backing, or the distance. More texture will not help.

**Wrong size is seen before anything else.** Check next to the character: door handle at hand height, seat at knee height, table at elbow or below, steps climbable, bottles and cups that fit a hand, bricks and planks of believable size.

## Route and decisions
- Draw where the player first **sees** the need, **decides**, **acts** and **sees the result**. At 5 m/s a 1.2 s decision needs 6 m plus stopping distance before the last safe point.
- A landmark is seen, lost and seen again from a new side. Constant view removes the pleasure; no view for long removes the direction.
- Test the way **back**. Lines, light and signs that lead in may point at a wall on return.
- A promise is a debt: a castle with a road to it, a door with a handle, a lit window. Keep it, or show early why it is closed. Use one visual language for what can be used and what cannot.
- Tight then open gives relief; refuge with a long view gives control; a long view with no refuge gives fear. These are tools, not laws. Test where people stop.

## Composition
1. **Three planes:** a near edge, a playing plane, a far identifier. Move sideways by one body width: the far shape must not melt into the near one.
2. **Three sizes:** big shapes say where you can go, medium ones what each spot is, small ones who was here. Remove the small ones: nothing important may be lost. Remove the medium: the route must survive.
3. **One leader.** In each view decide what is seen first, second and third. When something else wins, take away its contrast or movement before adding any to the leader.
4. **Unequal amounts.** Not half and half. Large calm, small busy. One place of detail near the action, quiet around it.
5. **Rhythm with a reason to break.** Windows, columns and planks repeat because someone built them that way. The break marks an event.
6. **Gaps are shapes.** Keep empty space behind heads, hands, doors and the ball.
7. **Avoid touching edges:** a roof line that runs into a head, two outlines that share a line, an object that ends exactly at the picture edge.
8. Lines may lead, but only if they end near the goal.

Check with three flat pictures: walkable area white with goals and dangers coloured; a 160 px wide blurred thumbnail; a pure silhouette against the background.

## Tall phone screens
A wide outdoor view loses its sides at 390 × 844. Clues that stood left and right disappear.
- Give the phone its own field of view, distance and aim; put one clue on the vertical axis.
- Keep the lower corners free for thumbs. Messages go to the top, may wrap, and are never wider than the screen.
- Reactions to nearness must not fire at the start position.
- Test the playable game at this size, not only fixed views.

## Grey-box round
Boxes, true sizes, real camera, real controls, collision, one full loop with return and failure. Do not continue until:
- a stranger can say where to go and what can be used
- the widest character with the widest load passes and turns
- the camera never enters a wall on any allowed path
- each required target is visible long enough before the decision
- every seat, spawn side or view has the same necessary information
- the place already has a recognisable silhouette with no colour at all

Changing a wall costs a minute here and a day after texturing and baking.

## States
List every state now: day and night, closed and open, before and after the event, full and empty, broken, after loading a save, lowest quality. A layout that only works in one is unfinished.
