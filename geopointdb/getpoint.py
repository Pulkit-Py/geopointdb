import csv
import sqlite3
from pathlib import Path
from typing import List, Dict, Optional, Tuple, Any, Union

class LatLonFinder:
    """
    A class to find latitude and longitude coordinates for cities using an offline SQLite database.
    
    Args:
        db_file: Path to your own SQLite database. If not provided, uses the included one.
        csv_file: Path to a CSV file to search instead. It needs the columns city, country,
            lat, and lon or lng. It is loaded into memory, so no file is written.
    """
    
    def __init__(self, db_file: Optional[Union[str, Path]] = None, 
                 csv_file: Optional[Union[str, Path]] = None) -> None:
        if db_file and csv_file:
            raise ValueError("Pass either db_file or csv_file, not both.")
        if csv_file:
            self.db_file = None
            self.conn = self._load_csv(csv_file)
        else:
            self.db_file = Path(db_file) if db_file else Path(__file__).parent / "worldcities.db"
            if not self.db_file.exists():
                raise FileNotFoundError(f"City database not found: {self.db_file}")
            self.conn = sqlite3.connect(str(self.db_file))
        self.cur = self.conn.cursor()

    @staticmethod
    def _load_csv(csv_file: Union[str, Path]) -> sqlite3.Connection:
        """Load a CSV file into an in-memory database."""
        with open(csv_file, newline="", encoding="utf-8-sig") as f:
            rows = [
                (row["city"], row["country"], float(row["lat"]), float(row.get("lon") or row["lng"]))
                for row in csv.DictReader(f)
            ]
        conn = sqlite3.connect(":memory:")
        conn.execute("CREATE TABLE cities (city TEXT, country TEXT, lat REAL, lon REAL)")
        conn.executemany("INSERT INTO cities VALUES (?, ?, ?, ?)", rows)
        return conn

    def find_city(self, city_name: str) -> List[Dict[str, Any]]:
        """
        Find cities by name (case-insensitive partial match).
        
        Args:
            city_name: Full or partial city name to search for
            
        Returns:
            List of dictionaries containing city information (city, country, lat, lon)
        """
        city_name = f"%{city_name.lower()}%"
        self.cur.execute(
            "SELECT city, country, lat, lon FROM cities WHERE LOWER(city) LIKE ?",
            (city_name,)
        )
        rows = self.cur.fetchall()
        return [
            {"city": row[0], "country": row[1], "lat": row[2], "lon": row[3]}
            for row in rows
        ]

    def get_coordinates(
        self, city_name: str, country: Optional[str] = None
    ) -> Optional[Tuple[float, float]]:
        """
        Get coordinates for the first matching city.

        Args:
            city_name: Exact city name (case-insensitive)
            country: Exact country name (case-insensitive), or None for any country

        Returns:
            Tuple of (latitude, longitude) if found, None otherwise
        """
        if country is not None:
            # SQLite's built-in LOWER only handles ASCII. Compare country names
            # in Python so custom data such as "Österreich" works too.
            target = country.casefold()
            rows = self.conn.execute(
                "SELECT lat, lon, country FROM cities WHERE LOWER(city) = ?",
                (city_name.lower(),),
            )
            for lat, lon, name in rows:
                if name is not None and name.casefold() == target:
                    return lat, lon
            return None

        self.cur.execute(
            "SELECT lat, lon FROM cities WHERE LOWER(city) = ? LIMIT 1",
            (city_name.lower(),)
        )
        row = self.cur.fetchone()
        if row:
            return (row[0], row[1])
        return None

    def close(self) -> None:
        """Close the database connection."""
        self.conn.close()
        
    def __enter__(self):
        """Support for context manager protocol."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Ensure the database connection is closed when exiting the context."""
        self.close()
