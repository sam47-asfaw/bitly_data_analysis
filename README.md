# Bitly click analysis

Who was clicking US government links? This project explores 3,440 clicks on 1.usa.gov short links during one hour on 16 March 2012.

**What it finds**

- New York time sends over a third of the clicks. The state's transport site and NASA together take almost half of them.
- Denver seems to avoid Windows, at 31% of clicks. That is one automated program: without it, the figure is 84%.
- Clicks from Honolulu and Tokyo come almost entirely from Windows, and mostly go to US Navy sites.

## Try the demo

Open `demo/index.html` in a browser. Click a site, timezone or minute to filter the map, and switch automated clicks off to watch Denver change.

## Run the analysis

```
pip install -r requirements.txt
jupyter notebook bitly.ipynb
```

| File | What it is |
|---|---|
| `bitly.ipynb` | The analysis, with explanations and charts |
| `analysis.py` | Loading, cleaning and counting functions |
| `build_demo.py` | Rebuilds `demo/data.js` from the log |
| `test_analysis.py` | Tests, run with `pytest` |
| `example.txt` | The click log, one JSON record per line |

Map outlines in `demo/land.js` come from Natural Earth and the US Census Bureau.
