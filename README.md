# Te Han’s homepage and academic CV

This repository holds the GitHub Pages site and its downloadable CV. Edit publication records in `cv-data.json`. Each work has a stable record ID. The `publication_list` view orders the full bibliography, and `publications` selects the first-author papers and manuscripts.

The TESS TNO-2 and 2026 ED138 cards each reproduce Figure 1 from their respective papers by Han et al. (2026). The ED138 figure is a lossless WebP copy of the published PNG. [Eleven-object survey](https://arxiv.org/abs/2611.18452v1) · [ED138 precovery figure](https://arxiv.org/html/2610.40106v1#S2.F1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Run the following commands from the repository root with Python 3.9 or newer.

```sh
python3 -m pip install typst==0.15.2
python3 _cv/build.py
```

The build renders `Te_Han_CV.pdf` from `_cv/cv.typ` and updates the expandable CV panels in `index.html`. The site serves static HTML. The remaining profile markup and styles are in `index.html` and `style.css`. Preview with `python3 -m http.server 4000`.

The December 2026 bibliography reconciles the previous CV with [arXiv author records](https://arxiv.org/search/?searchtype=author&query=Han%2C+Te), [ORCID](https://orcid.org/0000-0002-7127-7643), [OpenAlex](https://openalex.org/A5049693659), Crossref journal records, and [Google Scholar](https://scholar.google.com/citations?user=aPLmEe8AAAAJ). Records retain their DOI and arXiv identifier when available. The catalogue includes journal papers, research notes, public preprints, the published erratum, and the TESS Science Conference III contribution. In-preparation manuscripts appear in the selected CV section.
