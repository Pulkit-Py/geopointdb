![geopointdb: find any city offline, no API key needed](https://raw.githubusercontent.com/Pulkit-Py/geopointdb/master/docs/social-preview.png)

# GeoPointDB

[![PyPI](https://img.shields.io/pypi/v/geopointdb)](https://pypi.org/project/geopointdb/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-blue.svg)](https://creativecommons.org/licenses/by/4.0/)

Look up city coordinates in Python **without an internet connection or API key**. GeoPointDB includes an SQLite database of 220,000+ cities and towns, and uses only the standard library.

## Install

```bash
pip install geopointdb
```

## Usage

```python
from geopointdb import LatLonFinder

with LatLonFinder() as finder:
    print(finder.get_coordinates("Tokyo"))
    # (35.6895, 139.69171)

    print(finder.find_city("Roorkee"))
    # [{'city': 'Roorkee', 'country': 'India', 'lat': 29.86632, 'lon': 77.89118}]
```

### Cities that share a name

`get_coordinates` returns the **first** match, which may not be the city you mean. For example, `"London"` returns London in Canada. Use `find_city` and filter by country:

```python
with LatLonFinder() as finder:
    london = next(
        c for c in finder.find_city("London")
        if c["city"] == "London" and c["country"] == "United Kingdom"
    )
    print(london["lat"], london["lon"])
```

### Use your own cities

```python
finder = LatLonFinder(csv_file="my_cities.csv")   # columns: city, country, lat, lon
finder = LatLonFinder(db_file="my_cities.db")     # a table called cities with the same columns
```

## API

| Method | Returns |
|---|---|
| `find_city(name)` | List of dictionaries with `city`, `country`, `lat` and `lon`. Matches part of a name and ignores case. |
| `get_coordinates(name)` | `(lat, lon)` for the first exact name match, or `None`. Ignores case. |
| `close()` | Closes the database. Not needed when you use `with`. |

## Development

```bash
git clone https://github.com/Pulkit-Py/geopointdb.git
cd geopointdb
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements-dev.txt
pip install -e .
pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute.

## License and data

- **Code:** [MIT](LICENSE)
- **City data:** from [GeoNames](https://www.geonames.org/), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It was converted to SQLite and reduced to city, country, latitude and longitude. If you redistribute the data, keep this credit.

## Author

[Pulkit Saini](https://github.com/Pulkit-Py)
