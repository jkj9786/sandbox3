# Mission Canvas website source

The generator behind missioncanvas.ai since 30 Nov 2026. Words live in `gen/pages.py`, the building blocks in
`gen/blocks.py` (edit there; every page follows), photos in `gen/photos.py` (each used once).

    git clone https://github.com/pretendhome/missioncanvas.ai.git live   # the published site, copied first
    cd gen && python build.py sandbox ../preview/sandbox3                  # review copy: noindex, Refs prefixed sbx
    cd gen && python build.py live ../preview/live-build                   # what goes to missioncanvas.ai
    python gen/linkcheck.py https://<served copy>/ live                    # links, Refs, every old address

Needs Python 3 with Pillow. The previous site is archived in pretendhome/missioncanvas.ai at tag site-archive-2026-11-30.
