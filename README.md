# Prompt Engineering Challenge

Four exercises in prompt design, from explaining a rendering algorithm to specifying a working API. Each exercise pairs a prompt with a reason for choosing the technique and a concrete way to check the response.

## Exercises

| Exercise | Technique | Goal |
| --- | --- | --- |
| [Ray tracing](#ray-tracing) | Step-by-step explanation | Trace how camera rays and lighting contribute to a pixel's color. |
| [Place value](#place-value) | One-shot prompting | Use a worked example to expand the integer 142,981 by place value. |
| [Machiavelli in *A Song of Ice and Fire*](#machiavelli-in-a-song-of-ice-and-fire) | Evidence-based comparison | Connect actions in the novels to ideas from *The Prince*. |
| [FastAPI item endpoint](#fastapi-item-endpoint) | Specification with acceptance criteria | Validate a request and return the item with a generated UUID. |

## Ray Tracing

### Prompt

> How does a ray tracer calculate the color of one pixel? Explain it for someone who can program but is new to computer graphics. Break the explanation into ordered steps, using a camera, a sphere, and a light as a concrete example. Cover the camera ray, the nearest ray-object intersection, direct lighting, shadows, reflection, and refraction. End with a worked average of two equally weighted linear RGB samples: (0.8, 0.2, 0.0) and (0.4, 0.2, 0.2).

### Why this prompt works

The prompt asks for one step at a time, following the ray from the camera through the scene and then following any secondary rays. This keeps the explanation grounded in a concrete example and makes each stage—visibility, lighting, and recursive effects—easier to understand and check.

### Reference answer

1. **Generate the camera ray.** The camera maps the pixel's position on the image plane to a ray that starts at the camera and travels through that pixel into the scene.
2. **Find the nearest intersection.** Test the ray against scene objects, such as a sphere, and keep the closest hit in front of the camera. If there is no hit, use the scene's background color. At a hit, record the point, surface normal, and material.
3. **Compute direct lighting.** For a sphere with a matte material, estimate its directly lit color from the light's color and strength, the material, and the angle between the surface normal and the direction to the light. A surface facing the light receives more illumination.
4. **Check for shadows.** Cast a shadow ray from the hit point toward the light. If another object blocks the path, the point is in shadow from that light, so that light contributes no direct illumination there.
5. **Trace reflection.** If the material is reflective, reflect a ray around the surface normal and trace it recursively. The color returned by that ray contributes to the hit point's color in proportion to the material's reflectivity.
6. **Trace refraction.** If the material is transparent, compute a transmitted ray using the refractive indices on either side of the surface, and trace it recursively. Its returned color contributes according to the material's transparency; total internal reflection can prevent a transmitted ray.
7. **Average the samples.** For two equally weighted linear RGB samples, average each channel independently: ((0.8 + 0.4) / 2, (0.2 + 0.2) / 2, (0.0 + 0.2) / 2) = **(0.6, 0.2, 0.1)**. This linear RGB result is the pixel color before any display encoding.

### Further reading

See [“Photorealistic Rendering and the Ray-Tracing Algorithm” in *Physically Based Rendering*](https://www.pbr-book.org/4ed/Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm), especially its sections on ray-object intersections, light distribution, visibility, and indirect light transport.

## Place Value

### Prompt

> Decompose each integer by place value. For each number, provide a digit-by-digit table with the digit, its place, and its value; then write its multiplicative form and expanded sum. Here is a format example: for **3,052**, the table has 3 in the thousands place (3,000), 0 in the hundreds place (0), 5 in the tens place (50), and 2 in the ones place (2). Include the zero digit's place and show its value as zero. The multiplicative form is (3 × 1,000) + (0 × 100) + (5 × 10) + (2 × 1), and the expanded sum is 3,000 + 0 + 50 + 2 = 3,052. Now use that format to decompose **142.981**, where the period is the Brazilian thousands separator and the number is the integer **142,981**.

### Why this prompt works

One-shot prompting fits because the task has a clear, repeatable format and a single worked example can show the model exactly how to apply it. The example also makes the handling of a zero digit explicit, so the answer can preserve every place without mistakenly dropping or shifting digits.

### Reference answer

For **142.981** (the integer **142,981**):

| Digit | Place | Value |
| --- | --- | ---: |
| 1 | Hundred thousands | 100,000 |
| 4 | Ten thousands | 40,000 |
| 2 | Thousands | 2,000 |
| 9 | Hundreds | 900 |
| 8 | Tens | 80 |
| 1 | Ones | 1 |

**Multiplicative form:** (1 × 100,000) + (4 × 10,000) + (2 × 1,000) + (9 × 100) + (8 × 10) + (1 × 1)

**Expanded sum:** 100,000 + 40,000 + 2,000 + 900 + 80 + 1 = **142,981**

## Machiavelli in *A Song of Ice and Fire*

> **Spoiler notice:** This exercise discusses major plot events from the published *A Song of Ice and Fire* novels, including *A Game of Thrones*, *A Storm of Swords*, and *A Dance with Dragons*.

### Prompt

> Compare Petyr Baelish, Tywin Lannister, and Varys in the published *A Song of Ice and Fire* novels with specific political ideas in chapters XVII and XVIII of Niccolò Machiavelli's *The Prince*. For each character, choose one specific action from the novels, connect it to one clearly named concept from those chapters, and state a limit that prevents the comparison from becoming a simple one-to-one match. Support the action with a precise novel and chapter reference or a brief quotation, and support the concept with a chapter reference to *The Prince*. Distinguish what the text states from your interpretation. Treat every parallel as a literary interpretation; do not claim that George R. R. Martin was inspired by Machiavelli unless you can cite direct evidence such as a statement by Martin or a documented source. If no such evidence is available, say that influence is unproven. Use the table below as a model, and do not use the television adaptation as evidence.

### Why this prompt works

Requiring a **specific action** anchors each comparison in an event readers can locate in the novels. Naming a **political concept** makes the Machiavellian idea precise instead of treating Machiavelli as a general label for cunning. Stating a **limit** requires the analysis to account for differences in motive, context, outcome, or the character's political position. Together, these three elements make each interpretation easier to check against the texts.

### Reference table

| Character | Specific action in the published novels | Political concept from *The Prince* | Limit on the comparison |
| --- | --- | --- | --- |
| Petyr Baelish | In *A Game of Thrones* (Eddard XIII), Baelish offers to secure the City Watch for Ned, then turns the Watch against him during Ned's attempt to secure the succession. ([Novel: *A Game of Thrones*](https://www.penguinrandomhouse.com/books/108336/a-game-of-thrones-hbo-tie-in-edition-by-george-r-r-martin/)) | Chapter XVIII's fox: recognizing traps and using guile. His betrayal can be read as strategic deception. ([*The Prince*, chapters XVII–XVIII](https://www.gutenberg.org/cache/epub/1232/pg1232-images.html)) | The fox-and-lion passage concerns a prince's use of force and fraud in maintaining rule. Baelish is a courtier pursuing personal advancement, not a sovereign defending a state; the analogy does not establish that he follows Machiavelli.
| Tywin Lannister | In *A Storm of Swords* (Tyrion VI), Tywin acknowledges that he supported the Freys' and Boltons' massacre of Robb Stark and his followers at the Red Wedding to end the war. ([Novel: *A Storm of Swords*](https://www.penguinrandomhouse.com/books/108341/a-storm-of-swords-by-george-r-r-martin/)) | Chapter XVII weighs fear, cruelty, political order, and the risk of being hated. The massacre can be examined as coercive rule intended to secure power. ([*The Prince*, chapters XVII–XVIII](https://www.gutenberg.org/cache/epub/1232/pg1232-images.html)) | Machiavelli cautions that a ruler should avoid hatred; the massacre's brutality and violation of guest right may create enduring enmity. Tywin's success in the immediate conflict does not prove lasting political security.
| Varys | In the *A Dance with Dragons* epilogue, Varys kills Kevan Lannister and explains that Kevan's effective governance would frustrate his plans for Aegon. ([Novel: *A Dance with Dragons*](https://www.penguinrandomhouse.com/books/108334/a-dance-with-dragons-by-george-r-r-martin/)) | Chapter XVIII discusses keeping faith, deception, and the fox's ability to detect snares. Varys's covert manipulation can be read through that framework. ([*The Prince*, chapters XVII–XVIII](https://www.gutenberg.org/cache/epub/1232/pg1232-images.html)) | Varys presents his actions as serving the realm, while his methods involve secret violence and political destabilization. The comparison cannot settle whether his stated public purpose is sincere or whether the outcome will be stability.

These are interpretive parallels, not claims about authorial influence. To establish that Martin drew on *The Prince*, an answer would need direct evidence from Martin or a documented source, not just resemblance between texts.

## FastAPI Item Endpoint

### Prompt

> Implement a FastAPI application in `main.py` with `POST /items`. Use Pydantic v2 request and response models. The JSON request fields are `nome` (a string of at most 25 characters), `valor` (a float), and `data` (an ISO date on or before the server's current date). Evaluate the current date for each request so the date rule stays current. For every valid request, return the three validated fields and an `id` containing a newly generated UUID from `uuid4()`. Return HTTP 422 for a name longer than 25 characters, a date after today, or a value that cannot be parsed as a float. Keep request and response models separate. Include setup and startup commands and a `curl` example.

### Why this prompt works

Acceptance criteria turn broad requirements into observable behavior: the route and field names are fixed, boundary and invalid inputs have explicit outcomes, and successful responses must preserve the validated data while producing a UUID. Those criteria can be checked with concrete HTTP requests, including a pair of identical requests to confirm each success gets a distinct identifier.

### Setup and run

From the repository root, create and activate a virtual environment, install the dependencies, and start the server:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

In another terminal, send a valid request (replace the example date with today or an earlier date):

```sh
curl -i -X POST http://127.0.0.1:8000/items \
  -H 'Content-Type: application/json' \
  -d '{"nome":"Notebook","valor":1299.9,"data":"2025-01-15"}'
```

A successful response has status `200` and JSON fields `nome`, `valor`, `data`, and `id`; `id` is a UUID generated for that request.
