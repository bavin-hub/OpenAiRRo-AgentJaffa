import pycountry
import geonamescache

# pip install pycountry
# pip install geonamescache

class Utils:
    def _get_all_countries_and_cities_(self):
        countries = [c.name for c in pycountry.countries]
        gc = geonamescache.GeonamesCache()
        cities = {c["name"].lower() for c in gc.get_cities().values()}
        return countries, cities
