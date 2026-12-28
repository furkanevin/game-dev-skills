# Eyes, mouth and cloth: sources and evidence

Collected 28 December 2026. "Read" means the page or file itself was opened. "Search summary" means only a search engine's summary was seen; treat those as weaker.

## Eyes: construction
- **Two layers, refraction, collected light, pupil size, dark rim** are the parts of Unity HDRP's eye shader. Read: [Understand eyes](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.0/manual/understand-eyes.html), [Eye shader](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@13.1/manual/eye-shader.html). It describes the iris as flat and *under* the cornea, and the limbus as the darkened border.
- CryEngine's eye shader has an iris depth setting because the game mesh is a plain sphere. Search summary: [CryEngine](https://www.cryengine.com/docs/static/engines/cryengine-3/categories/1114113/pages/15728675).
- The clear layer makes the pupil look larger and shifts it at an angle. Search summary of a [patent text](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9336622).
- **Anime eyes in a shader**, with layer order, moving lights, blink and the reshaped profile. Read: [anime-pilot face page](https://github.com/andrewtdiz/anime-pilot/blob/HEAD/.claude/skills/anime-character-in-code/references/face.md), MIT.
- **Clay-style eyes.** Frames of the official *Draw a Lie* trailer ([Steam](https://store.steampowered.com/app/5613190/Draw_a_Lie/)) were viewed and measured: thick separate lids, white ball, iris with a torn, drawn edge that changes between frames, visible dabs on the skin. In a two-second close-up the picture ran at 60 frames, but face changes arrived in steps about 10 frames apart. The background stayed calm.
- **R.E.P.O.**: large white eyes, tiny pupils, pupil size used as expression. Search summaries only: [wiki](https://repo-2025horror.fandom.com/wiki/Semibot), [article](https://tech.yahoo.com/gaming/articles/repos-next-matchmaking-expressions-no-134158538.html).
- Frog and toad pupils: seven main shapes in more than 3,200 species, horizontal slits most common. Search summary: [Science News](https://www.sciencenews.org/article/frog-toad-pupil-eye-seven-different-shapes).

## Eyes: behaviour
- Jump duration grows nearly linearly with size between 5° and 50° (D = D0 + d·A); talking and listening differ. Search summary of [Eyes Alive](https://www.cis.upenn.edu/~badler/papers/EyesAlive.pdf). The PDF could not be opened, so the usual values (about 21 ms + 2.2 ms per degree) are **unverified**.
- Combined eye and head motion: [Andrist and others](https://pages.cs.wisc.edu/~bilge/pubs/2012/ICMI12-W-Andrist.pdf). Search summary.
- Closing 40–47% faster than opening: [optoelectronic study](https://pubmed.ncbi.nlm.nih.gov/18565090/). Search summary. Total length and rate vary widely between studies (about 0.1–0.4 s; 10–19 per minute).

## Cloth
- Pose-driven wrinkle maps: two maps, stretched and squeezed, blended by a weight; weights can come from bone poses. Search summaries: [Hughes, thesis](https://publications.scss.tcd.ie/theses/diss/2011/TCD-SCSS-DISSERTATION-2011-057.pdf).
- Per-joint wrinkles merged across the garment: Wang and others 2010. Search summary only.
- Diagnosis table for limbs joined by a sheet, wrong weights and volume loss. Read: [deformation page](https://github.com/gokayfem/conceptual-smooth-rigging/blob/HEAD/skills/conceptual-smooth-rigging/references/deformation.md).

## Improving by image comparison
Read: a [post](https://x.com/Che0dan/status/2137065298943766818) and its picture showing an agent's own check sheets: outline masks, gap maps, before and after beside the reference, each part alone, several angles. The author warns about overfitting to one angle or brightness. One person's report, no measurements.
