"""Ensure the synthetic UI cannot request external assets by its declared policy."""

from html.parser import HTMLParser
from pathlib import Path

FILE = Path(__file__).parent / "fixtures/interaction/index.html"


class Inspect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.csp = None
        self.external_resources = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "content-security-policy":
            self.csp = attrs.get("content")
        if tag in {"script", "iframe", "img", "link"} and (attrs.get("src") or attrs.get("href")):
            self.external_resources.append(tag)


def test_fixture_blocks_network_and_has_no_external_resources():
    parser = Inspect()
    parser.feed(FILE.read_text(encoding="utf-8"))
    assert "default-src 'none'" in parser.csp
    assert "connect-src 'none'" in parser.csp
    assert "form-action 'none'" in parser.csp
    assert parser.external_resources == []
