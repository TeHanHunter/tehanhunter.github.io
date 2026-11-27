# tehanhunter.github.io

Personal homepage hosted by GitHub Pages.

## Shared CV database

The CV section of `index.html`, `cv-data.json`, and `Te_Han_CV.pdf` are generated from the shared `Te_Han_CV` source repository. That repository stores sectioned JSON records, document selections, LaTeX templates, and build scripts. Edit its `data/` records rather than maintaining separate copies of CV facts here.

From the CV source repository:

```bash
python3 scripts/build_cv.py
python3 scripts/test_cvdb.py
python3 scripts/export_site.py --site-dir /path/to/this/checkout
```

Review the generated PDF and homepage, then commit and push the website changes. The export provides static HTML and includes only public fields. The surrounding research content and page styling remain maintained in this website repository.
