"""No email address or phone number ships in the public build beyond an explicit allowlist.
Every file in dist/ is read: text files whole, the SQLite database cell by cell, and images and icons as the
printable text inside them (metadata such as EXIF, XMP or PNG text chunks can carry an address)."""
import contextlib
import csv
from hashlib import sha256
import io
import json
import re
import sqlite3
import struct
import tempfile
import unittest
import zipfile
from xml.etree import ElementTree
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import TextStringObject, IndirectObject

from consulting_contract import CONSULTING_PAGES


ROOT = Path(__file__).resolve().parents[1]
TEXT = {".html", ".json", ".csv", ".xml", ".txt", ".js", ".svg", ".css", ".md", ".cff", ".bib", ".ris", ".py", ".sha256", ".jsonld"}
# Host config files such as _headers and _redirects have no suffix and are text.
BINARY = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico", ".avif", ".pdf", ".woff", ".woff2", ".ttf"}
PRINTABLE = re.compile(rb"[\x20-\x7e]{6,}")
# The build moves the app code and the sidecar data out of index.html into content-hashed files in js/.
# They are scanned under a stable name, so the allowlist does not change with every build.
BUNDLE = re.compile(r"^js/([a-z]+)\.[0-9a-f]{12}\.js$")
PRESENTATION = re.compile(r"^presentation/(archive|company-benchflow|company-bespoke_labs)\.[0-9a-f]{16}\.json$")


def stable_name(name):
    return PRESENTATION.sub(r"presentation/\1.json", BUNDLE.sub(r"js/\1.js", name))
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
PHONE = re.compile(r"""tel:
    | (?<![\w.$£€+-]) (?:\+1[ .-]?)? (?:\(\d{3}\)\ ?|\d{3}[ .-]) \d{3}[ .-]\d{4} (?![\w%-]|\.\d)
    | (?<![\w.]) \+\d{1,3} (?:[ -]\(?\d{1,4}\)?){2,4} (?![\w%]|\.\d)
    | (?<![\w.]) \+\d{10,14} (?![\w.])""", re.I | re.X)
# index.html is scanned as three places: its About panel, its embedded canonical dataset and the rest.
SECTIONS = {"about": re.compile(r'<article\b[^>]*\bid="about"[^>]*>.*?</article>', re.S),
            "research-data": re.compile(r'<script\b[^>]*\bid="research-data"[^>]*>.*?</script>', re.S)}
METHOD_CORRECTIONS = re.compile(r'<aside\b[^>]*\bid="corrections"[^>]*>.*?</aside>', re.S)
# Every address that may ship, and the only places it may appear.
ALLOWED = {
    # The publisher's public address for corrections and consulting inquiries.
    "musa@sciencetostartup.com": {"explore/index.html#about", "method/index.html#corrections",
                                "contact/index.html", "contact.md",
                                "consulting/capability-statement.pdf",
                                "consulting/consulting-proposal-and-vendor-templates.zip",
                                *(route.lstrip('/') + 'index.html' for route in CONSULTING_PAGES),
                                *(route.strip('/') + '.md' for route in CONSULTING_PAGES)},
    # Role address Bespoke Labs publishes for domain experts on https://bespokelabs.ai/contact
    # (checked 2026-10-23); the reviewed Work route cites that page. The same
    # record's complete research now also loads through its company detail asset.
    "experts@bespokelabs.ai": {"work-routes.json", "js/data.js", "presentation/company-bespoke_labs.json"},
    # A named person's address quoted in canonical claim benchflow.claim.worker_opportunities-0.
    # Dataset 2.5.0 is pinned, so it stays in canonical-derived files until the pending 2.5.1
    # release removes it. It must never appear in Work routes or a static page.
    "xiangyi@benchflow.ai": {"research.json", "claims.csv", "observatory.sqlite", "presentation/archive.json", "presentation/company-benchflow.json"},
}


def sqlite_text(path):
    with contextlib.closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as con:
        for (table,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table'"):
            for row in con.execute(f'SELECT * FROM "{table}"'):
                yield from (value for value in row if isinstance(value, str))


def printable_text(path):
    """The runs of printable ASCII inside a binary file, as the strings tool shows them."""
    return "\n".join(run.decode("ascii") for run in PRINTABLE.findall(path.read_bytes()))


def font_text(content):
    """Read SFNT name metadata; glyph instructions are binary, not contact text."""
    try:
        count = struct.unpack_from('>H', content, 4)[0]
        if content[:4] not in {b'\x00\x01\x00\x00', b'OTTO', b'true'}:
            raise ValueError('Unsupported font header')
        strings = []
        for index in range(count):
            tag, _, offset, size = struct.unpack_from('>4sIII', content, 12 + 16 * index)
            if offset + size > len(content):
                raise ValueError('Truncated font table')
            if tag == b'name':
                _, records, start = struct.unpack_from('>HHH', content, offset)
                for item in range(records):
                    platform, _, _, _, length, position = struct.unpack_from('>HHHHHH', content, offset + 6 + 12 * item)
                    begin, end = offset + start + position, offset + start + position + length
                    if begin < offset or end > offset + size:
                        raise ValueError('Truncated font name')
                    strings.append(content[begin:end].decode('utf-16-be' if platform in {0, 3} else 'mac_roman'))
            elif tag in {b'meta', b'SVG '}:
                strings.append(content[offset:offset + size].decode('utf-8', errors='replace'))
        return '\n'.join(strings)
    except (struct.error, UnicodeError, ValueError) as error:
        raise AssertionError('Unreadable public font metadata: ' + str(error)) from error


def pdf_text(content):
    """Inspect decoded PDF text and strings, rather than compressed/font bytes.

    Binary font data and drawing coordinates are not personal contact text.
    Text extraction includes compressed page streams; object traversal covers
    metadata, annotations, actions and other PDF strings. Attachments are not
    permitted in this research PDF.
    """
    reader = PdfReader(io.BytesIO(content), strict=True)
    if reader.attachments:
        raise AssertionError('Public report PDF must not contain attachments')
    strings = [page.extract_text() or '' for page in reader.pages]
    visited = set()
    def walk(value):
        if isinstance(value, IndirectObject):
            key = (value.idnum, value.generation)
            if key in visited:
                return
            visited.add(key)
            walk(value.get_object())
        elif isinstance(value, TextStringObject):
            strings.append(str(value))
        elif isinstance(value, dict):
            for item in value.values():
                walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                walk(item)
    walk(reader.trailer)
    return '\n'.join(strings)


def docx_text(content):
    """Scan Word text, hyperlinks and document properties, including text split across runs."""
    strings = []
    with zipfile.ZipFile(io.BytesIO(content)) as document:
        for part in document.infolist():
            if part.is_dir():
                continue
            payload = document.read(part)
            if part.filename.endswith((".xml", ".rels")):
                root = ElementTree.fromstring(payload)
                strings.append(payload.decode("utf-8"))
                for node in root.iter():
                    strings.extend(node.attrib.values())
                    if node.text:
                        strings.append(node.text)
                for paragraph in root.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"):
                    strings.append("".join(paragraph.itertext()))
            elif Path(part.filename).suffix.lower() in {".jpg", ".jpeg", ".png"}:
                strings.extend(run.decode("ascii") for run in PRINTABLE.findall(payload))
            else:
                raise AssertionError("Unscanned Word document part: " + part.filename)
    return "\n".join(strings)


# Consecutive SWE-CI totals such as "985 997 1020" resemble a US phone number.
# Only split numerical series in the exact reviewed files. All other fields and
# any altered bytes still go through the complete scan, including inside ZIPs.
COUNT_SERIES = {
    "64121fb24ad7af4b42bd46685e8501a09804d5d0c306b3696e8f77235c271047": "counts",
    "582c0d600eeafdb64d516585ac580598850fe5b86a3a4e938747a3431fef51bc": "raw_counts",
}


def csv_scan_text(content):
    text = content.decode("utf-8")
    field = COUNT_SERIES.get(sha256(content).hexdigest())
    if not field:
        return text
    source = csv.reader(io.StringIO(text))
    header = next(source)
    column = header.index(field)
    lines = [",".join(header)]
    for row in source:
        if not re.fullmatch(r"[0-9]+(?: [0-9]+)*", row[column]):
            raise AssertionError("Non-numeric pass total")
        row[column] = "|".join(row[column].split())
        lines.append(",".join(row))
    return "\n".join(lines)


def places(dist):
    for path in sorted(p for p in dist.rglob("*") if p.is_file()):
        name = stable_name(path.relative_to(dist).as_posix())
        if path.suffix == ".sqlite":
            yield name, "\n".join(sqlite_text(path))
        elif path.suffix == ".zip":
            collected = []
            with zipfile.ZipFile(path) as archive:
                for member in archive.infolist():
                    content = archive.read(member)
                    suffix = Path(member.filename).suffix.lower()
                    if suffix == ".sqlite":
                        with tempfile.NamedTemporaryFile(suffix=".sqlite") as extracted:
                            extracted.write(content)
                            extracted.flush()
                            collected.extend(sqlite_text(Path(extracted.name)))
                    elif suffix == ".csv":
                        collected.append(csv_scan_text(content))
                    elif suffix in TEXT or not suffix:
                        collected.append(content.decode("utf-8"))
                    elif suffix == ".docx":
                        collected.append(docx_text(content))
                    elif suffix == '.pdf':
                        collected.append(pdf_text(content))
                    elif suffix == '.ttf':
                        collected.append(font_text(content))
                    elif suffix in BINARY:
                        collected.append("\n".join(run.decode("ascii") for run in PRINTABLE.findall(content)))
                    else:
                        raise AssertionError("Unscanned archive member: " + member.filename)
            yield name, "\n".join(collected)
        elif path.suffix == ".docx":
            yield name, docx_text(path.read_bytes())
        elif path.suffix == '.pdf':
            yield name, pdf_text(path.read_bytes())
        elif path.suffix == '.ttf':
            yield name, font_text(path.read_bytes())
        elif path.suffix in BINARY:
            yield name, printable_text(path)
        elif path.suffix == ".csv":
            yield name, csv_scan_text(path.read_bytes())
        elif path.suffix in TEXT or not path.suffix:
            text = path.read_text()
            if name == "explore/index.html":
                for section, pattern in SECTIONS.items():
                    yield name + "#" + section, "\n".join(pattern.findall(text))
                    text = pattern.sub("", text)
            elif name == "method/index.html":
                yield name + "#corrections", "\n".join(METHOD_CORRECTIONS.findall(text))
                text = METHOD_CORRECTIONS.sub("", text)
            yield name, text


class PrivacySectionTests(unittest.TestCase):
    def test_only_reviewed_numeric_series_are_split(self):
        released = ROOT / "web/studies/when-the-pass-count-holds/data/Long-Horizon-Coding-Dataset.zip"
        with zipfile.ZipFile(released) as archive:
            data = archive.read("results/runs.csv")
        self.assertRegex(data.decode(), PHONE)
        self.assertNotRegex(csv_scan_text(data), PHONE)
        changed = data.replace(b"985 997 1020", b"415 555 0123", 1)
        self.assertIn("415 555 0123", csv_scan_text(changed))
        self.assertRegex(csv_scan_text(changed), PHONE)
        self.assertRegex(csv_scan_text(b"counts\n415 555 0123\n"), PHONE)

    def test_native_contact_allowlist_stays_within_the_correction_card(self):
        """The public publisher contact must not make the rest of Method an allowed email location."""
        address = "musa@sciencetostartup.com"
        with tempfile.TemporaryDirectory(prefix="privacy-sections-") as directory:
            root = Path(directory)
            (root / "method").mkdir()
            card = f'<aside class="method-corrections" id="corrections"><a href="mailto:{address}">Correct this</a></aside>'
            (root / "method/index.html").write_text(f'<main><p>{address}</p>{card}</main>')
            scanned = dict(places(root))
        self.assertEqual(scanned["method/index.html#corrections"], card)
        self.assertIn(address, scanned["method/index.html"])
        self.assertNotIn("<aside", scanned["method/index.html"])
        self.assertIn("method/index.html#corrections", ALLOWED[address])
        self.assertNotIn("method/index.html", ALLOWED[address])
        self.assertNotIn("method/index.html#corrections", ALLOWED.get("someone@example.com", ()))


class WordPrivacyTests(unittest.TestCase):
    def test_word_parts_inside_a_download_are_scanned(self):
        document = io.BytesIO()
        with zipfile.ZipFile(document, "w") as inner:
            inner.writestr("word/document.xml", (
                '<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                '<w:r><w:t>private@</w:t></w:r><w:r><w:t>example.org</w:t></w:r></w:p>'
            ))
            inner.writestr("word/_rels/document.xml.rels", '<rel Target="mailto:link@example.org"/>')
            inner.writestr("docProps/core.xml", "<creator>metadata@example.org</creator>")
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "materials.zip"
            with zipfile.ZipFile(target, "w") as outer:
                outer.writestr("example.docx", document.getvalue())
            text = dict(places(Path(folder)))["materials.zip"]
        for address in ("private@example.org", "link@example.org", "metadata@example.org"):
            self.assertIn(address, text)
        with zipfile.ZipFile(document, "a") as inner:
            inner.writestr("word/embeddings/private.bin", b"unreviewed")
        with self.assertRaisesRegex(AssertionError, "Unscanned Word document part"):
            docx_text(document.getvalue())


class FontMetadataTests(unittest.TestCase):
    def test_unicode_names_are_scanned_without_treating_glyph_bytes_as_contacts(self):
        value = 'Private name@example.org +1 415-555-0123'.encode('utf-16-be')
        names = struct.pack('>HHH', 0, 1, 18) + struct.pack('>HHHHHH', 3, 1, 0x409, 1, len(value), 0) + value
        glyphs = b'l%@t.duw'
        header = struct.pack('>4sHHHH', b'\x00\x01\x00\x00', 2, 32, 1, 0)
        tables = struct.pack('>4sIII', b'name', 0, 44, len(names)) + struct.pack('>4sIII', b'glyf', 0, 44 + len(names), len(glyphs))
        text = font_text(header + tables + names + glyphs)
        self.assertRegex(text, EMAIL)
        self.assertRegex(text, PHONE)
        self.assertNotIn('l%@t.duw', text)
        with self.assertRaisesRegex(AssertionError, 'Unreadable public font metadata'):
            font_text(header + tables)


class PublicPrivacyTests(unittest.TestCase):
    def test_pdf_scan_reads_decoded_metadata_and_rejects_attachments(self):
        writer = PdfWriter()
        writer.add_blank_page(width=612, height=792)
        writer.add_metadata({'/Title': 'Private name@example.org +1 415-555-0123'})
        stream = io.BytesIO()
        writer.write(stream)
        text = pdf_text(stream.getvalue())
        self.assertRegex(text, EMAIL)
        self.assertRegex(text, PHONE)
        writer.add_attachment('private.txt', b'name@example.org')
        stream = io.BytesIO()
        writer.write(stream)
        with self.assertRaisesRegex(AssertionError, 'attachments'):
            pdf_text(stream.getvalue())

    @classmethod
    def setUpClass(cls):
        cls.places = {}
        for place, text in places(ROOT / "dist"):
            cls.places[place] = cls.places.get(place, "") + "\n" + text

    def test_scan_covers_every_dist_file(self):
        """No export escapes the scan: every file in dist/ is text, SQLite or a known binary type (coordinator A4)."""
        dist = ROOT / "dist"
        files = {stable_name(p.relative_to(dist).as_posix()) for p in dist.rglob("*") if p.is_file()}
        self.assertEqual(files, {place.split("#", 1)[0] for place in self.places})
        for place in ("_headers", "_redirects", "assets/favicon.svg", "assets/logos/mercor.svg", "favicon.ico", "assets/share/sciencetostartup-1200x630.png"):
            self.assertIn(place, self.places)

    def test_scan_reads_every_public_text(self):
        for place in ("index.html", "explore/index.html", "explore/index.html#about", "explore/index.html#research-data", "presentation/archive.json", "presentation/company-benchflow.json", "observatory.sqlite", "js/app.js", "js/data.js",
                      "research.json", "claims.csv", "work-routes.json", "sitemap.xml", "companies/index.html",
                      "work/index.html", "method/index.html", "method/index.html#corrections", "404.html", "business-health.json", "company-events.json",
                      "source-updates.json", "link-health.json", "manifest.json", "robots.txt", "_headers"):
            self.assertTrue(self.places.get(place), place)
        companies = json.loads((ROOT / "data/canonical.json").read_text())["companies"]
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        from research_report import build_context
        from research_pages import _new_company, entity_url
        context = build_context(ROOT)
        added = {entity_url(entity, context).strip('/') + '/index.html'
                 for entity in context['graph']['entities'] if _new_company(context, entity)}
        current_path = ROOT / 'data/current-companies.json'
        current = json.loads(current_path.read_text())["entries"] if current_path.exists() else []
        added |= {f"company/{entry['entity_id']}/index.html" for entry in current}
        profiles = {f"company/{c['id']}/index.html" for c in companies} | added
        source_indexes = set()
        for profile in profiles:
            source_route = "/" + profile.removesuffix("index.html") + "work-sources/"
            if f'href="{source_route}"' in (ROOT / "dist" / profile).read_text():
                source_indexes.add(source_route.lstrip("/") + "index.html")
        self.assertIn("company/afterquery/work-sources/index.html", source_indexes)
        for index in source_indexes:
            self.assertTrue(self.places.get(index, "").strip(), index)
        pages = profiles | source_indexes
        twins = {name.removesuffix("/index.html") + ".md" for name in pages}
        self.assertEqual({p for p in self.places if p.startswith("company/")}, pages | twins)

    def test_only_allowlisted_email_addresses_ship(self):
        found = {(address.lower(), place) for place, text in self.places.items() for address in EMAIL.findall(text)}
        self.assertEqual(sorted(f"{address} in {place}" for address, place in found
                                if place not in ALLOWED.get(address, ())), [])

    def test_benchflow_address_stays_out_of_work_data_and_bundles(self):
        """Main removed this address from Work routes on 23 Oct; only the pinned 2.5.0 dataset files still carry it (coordinator E1)."""
        for place in ("work-routes.json", "js/data.js", "js/app.js"):
            self.assertNotIn("@benchflow.ai", self.places[place], place)

    def test_no_phone_numbers_ship(self):
        self.assertEqual(sorted(f"{match.group(0)!r} in {place}" for place, text in self.places.items()
                                for match in PHONE.finditer(text)), [])

    def test_patterns_catch_common_formats(self):
        for text in ("Write to jane.doe+ai@example.co.uk today", "JANE@EXAMPLE.COM"):
            self.assertRegex(text, EMAIL)
        for text in ("+1 415-555-0123", "(415) 555-0123", "415.555.0123", "+44 20 7946 0958",
                     "+14155550123", '<a href="tel:4155550123">'):
            self.assertRegex(text, PHONE)
        for text in ("+44.7% reported", "+21.4%", "2026-10-23", "FY2024 2025 2026", "$135,107,000", "v1.300.1234"):
            self.assertNotRegex(text, PHONE)


if __name__ == "__main__":
    unittest.main()
