# Prompt Engineering Challenge

Four exercises in prompt design, from explaining a rendering algorithm to specifying a working API. Each exercise pairs a prompt with a reason for choosing the technique and a concrete way to check the response.

## Exercises

| Exercise | Technique | Goal |
| --- | --- | --- |
| [Ray tracing](#ray-tracing) | Step-by-step explanation | Trace how camera rays and lighting contribute to a pixel's color. |
| Place value | One-shot prompting | Use a worked example to expand the integer 142,981 by place value. |
| Machiavelli in *A Song of Ice and Fire* | Evidence-based comparison | Connect actions in the novels to ideas from *The Prince*. |
| FastAPI item endpoint | Specification with acceptance criteria | Validate a request and return the item with a generated UUID. |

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
