# Honest Notes & Limitations (`entry.png`)

1. **Dense 1-Line Dispatch Rows**:
   Fitting 43 numbered dispatches (`04`–`46`) into two 495px-wide columns requires compact `10px` body text and occasional abbreviations (`6 mos`, `14M`, `SCOTUS`). While crisp at 1024×1024, reading on small mobile screens requires zooming in.

2. **One Remaining Paired Row**:
   Row `#31` pairs two DRC items (cobalt export ban + Bundibugyo Ebola vaccine trial) to keep the 46-story / 11-region balance intact; all other 45 items are single-topic dispatches.

3. **Simplified Vector World Map**:
   Continent polygons are hand-authored low-vertex outlines rather than full GIS shapefiles. Dense European and Middle Eastern pins cluster closely at 536×186px, though numbered markers `1`, `2`, `3` cleanly anchor the 3 lead stories.

4. **Flat Geometric PIL Illustrations**:
   All 7 scenes are minimalist geometric compositions drawn with Pillow primitives (rectangles, polygons, ellipses, lines) rather than detailed raster art, so complex events (Hormuz F-16 rescue, Gambia marble-ballot drums, Mercosur split) are symbolic.
