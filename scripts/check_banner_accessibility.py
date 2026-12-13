"""Static SVG accessibility checks; no browser or external image hosting required."""
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]


def validate_banner(path):
    svg = ElementTree.parse(path).getroot()
    assert svg.tag.endswith("svg"), f"{path.name}: not SVG"
    assert svg.get("role") == "img", f"{path.name}: missing image role"
    refs = set(svg.get("aria-labelledby", "").split())
    assert {"title", "desc"} <= refs, f"{path.name}: missing label references"
    elements = {
        element.get("id"): (element.text or "").strip()
        for element in svg.iter()
        if element.get("id") in {"title", "desc"}
    }
    assert elements.get("title"), f"{path.name}: missing accessible title"
    assert elements.get("desc"), f"{path.name}: missing accessible description"
    view_box = svg.get("viewBox", "").replace(",", " ").split()
    try:
        coordinates = [float(value) for value in view_box]
    except ValueError as exc:
        raise AssertionError(f"{path.name}: invalid responsive viewBox") from exc
    assert len(coordinates) == 4, f"{path.name}: viewBox must contain four numbers"
    assert all(__import__("math").isfinite(value) for value in coordinates), f"{path.name}: non-finite viewBox"
    assert coordinates[2] > 0 and coordinates[3] > 0, f"{path.name}: viewBox dimensions must be positive"


def main():
    for filename in ("profile-banner.svg", "profile-banner-mobile.svg"):
        validate_banner(ROOT / "assets" / filename)
    print("PASS: both GitHub profile banners expose title and description")


if __name__ == "__main__":
    main()
