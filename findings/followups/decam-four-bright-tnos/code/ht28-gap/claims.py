"""Repeat the designation-only literature checks and the public object lookups."""

import requests
import xml.etree.ElementTree as ET

for term in ["2026 HT28", "K26H28T"]:
    print(term)
    for svc, link, p in [
        (
            "OpenAlex",
            "https://api.openalex.org/works",
            {"filter": f'title_and_abstract.search:"{term}"', "per_page": 8},
        ),
        (
            "arXiv",
            "https://export.arxiv.org/api/query",
            {"search_query": f'all:"{term}"', "max_results": 8},
        ),
        ("Zenodo", "https://zenodo.org/api/records", {"q": f'"{term}"', "size": 8}),
    ]:
        try:
            r = requests.get(link, params=p, timeout=40)
            r.raise_for_status()
            if svc == "arXiv":
                n = ET.fromstring(r.content).findtext(
                    "{http://a9.com/-/spec/opensearch/1.1/}totalResults"
                )
            elif svc == "OpenAlex":
                n = r.json()["meta"]["count"]
            else:
                n = r.json()["hits"]["total"]
            print(svc, n)
        except Exception as err:
            print("Unavailable", svc, err)
z = requests.get(
    "https://data.minorplanetcenter.net/api/get-obs",
    json={"desigs": ["2026 HT28"], "output_format": ["OBS80"]},
    timeout=60,
)
z.raise_for_status()
print(z.json()[0]["OBS80"])
r = requests.get(
    "https://ssd-api.jpl.nasa.gov/sbdb.api", params={"sstr": "2026 HT28"}, timeout=60
)
r.raise_for_status()
print(
    {
        k: r.json()["orbit"][k]
        for k in ["data_arc", "first_obs", "last_obs", "n_obs_used"]
    }
)
