# Superstore sales dashboard

An interactive sales dashboard with six views: overview, regions, segments, products, year on year, and profitability. Every view can be filtered by year, region, segment and category.

Open `docs/index.html` in a browser. It is one file and needs no server.

![Dashboard overview](docs/overview.png)

## What the data shows

- Sales grew 20% in 2017 to $733,000, and profit grew 14%.
- Discounts decide profit. Lines sold at full price earn a 29.5% margin. As a group, lines discounted by more than 20% lose money.
- Tables lost $17,700 over four years, more than any other sub-category.
- Texas is the least profitable state, with a loss of $25,700.

## How it works

- `build.py` cleans the orders with pandas and packs them into the page.
- `template.html` holds the page. The charts are plain JavaScript and SVG, with no libraries.
- `powerbi/measures.dax` has the same KPIs as DAX measures for a Power BI version. They have not yet been run in Power BI.

```bash
pip install -r requirements.txt
python build.py
pytest
```

## Data

Tableau's Superstore sample, 2014 to 2017, without customer names. The company is fictional. The MIT license here covers the code, not the data.
