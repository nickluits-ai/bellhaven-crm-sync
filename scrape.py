"""Reads every Bellhaven community from the public website."""
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

BASE = "https://analyst-assessment-production.up.railway.app"


class Page(HTMLParser):
    """Collects the few things we need: links, the <h1>, and the <dt>/<dd> details."""

    def __init__(self, html):
        super().__init__()
        self.links, self.h1, self.details, self.text = [], "", {}, ""
        self._tag = self._label = None
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.append(dict(attrs).get("href") or "")
        if tag in ("h1", "dt", "dd"):
            self._tag = tag
        if tag == "dd":
            self.details[self._label] = []

    def handle_endtag(self, tag):
        if tag == self._tag:
            self._tag = None

    def handle_data(self, data):
        self.text += data
        data = data.strip()
        if not data:
            return
        if self._tag == "h1":
            self.h1 += data
        elif self._tag == "dt":
            self._label = data
        elif self._tag == "dd":
            self.details[self._label].append(data)


def get(path):
    with urllib.request.urlopen(BASE + path, timeout=30) as response:
        return Page(response.read().decode())


def parse_location(path, page):
    street, city_line = page.details["Address"]
    city, state, zip_code = re.fullmatch(r"(.+), ([A-Z]{2}) (\d{5})", city_line).groups()
    return {
        "name": page.h1, "street": street, "city": city, "state": state, "zip": zip_code,
        "care": page.details["Care Offerings"],
        "admin": " ".join(page.details.get("Administrator", [])),
        "phone": " ".join(page.details.get("Phone", [])),
        "url": BASE + path,
    }


def scrape():
    """Follow links from the homepage and every directory page.

    The homepage matters: Findlay is linked there but missing from the directory.
    """
    home = get("/")
    to_visit, seen, communities = ["/communities"], set(), set()
    pages = [home]
    while to_visit:
        path = to_visit.pop()
        if path in seen:
            continue
        seen.add(path)
        page = get(path)
        pages.append(page)
        to_visit += [link for link in page.links if link.startswith("/communities?page=")]
    for page in pages:
        communities |= {link for link in page.links if link.startswith("/communities/")}

    paths = sorted(communities)
    with ThreadPoolExecutor(5) as pool:   # a few at a time, to be quick but polite
        locations = [parse_location(path, page) for path, page in zip(paths, pool.map(get, paths))]

    # Stop if we found fewer than the site claims. Otherwise a broken page could
    # make a real community look like it left Bellhaven.
    claimed = re.search(r"(\d+) communities", home.text)
    if not claimed or len(locations) < int(claimed.group(1)):
        raise RuntimeError(f"Found {len(locations)} communities, but the site claims "
                           f"{claimed.group(1) if claimed else 'an unknown number'}. Stopping.")
    return locations


if __name__ == "__main__":
    found = scrape()
    print(len(found), "communities")
    for location in found[:3]:
        print(location)
