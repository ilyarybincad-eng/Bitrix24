# My Good Place — ESLD Presentation (by Mila)

A student presentation for the ESLD "My Good Place" project, told through a
fictional character named Mila.

## Files

| File | What it is |
|------|------------|
| `My_Good_Place_Mila.pptx` | The finished PowerPoint (10 slides). Open in PowerPoint or Google Slides. |
| `preview_full.png` | A single-image preview of all 10 slides. |
| `build_presentation.py` | Script that generates the `.pptx` (uses `python-pptx`). |
| `preview.html` | HTML mock-up used to render the preview image. |

## Slides

1. Title — *My Good Place / By: Mila*
2. Who Was I on Earth?
3. Why Am I in The Good Place?
4. My Good Place Home (Outside) — **placeholder for a photo of the house**
5. My Good Place Home (Inside) — **placeholder for a photo of the interior**
6. What My Home Says About Me
7. Character Scene — intro (full scene text is in the slide's speaker notes)
8. Character Scene — Meeting Eleanor (dialogue)
9. Character Scene — At My House (dialogue)
10. Reflection

## Adding photos

On slides 4 and 5 there are placeholder boxes labelled "Insert photo here".
In PowerPoint: `Insert → Pictures`, drop the photo over the box, and resize.

## Regenerating the .pptx

```bash
pip install python-pptx
python3 build_presentation.py
```
