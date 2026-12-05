from selectolax.lexbor import LexborHTMLParser, LexborNode


def _parse_filter_items(html: str) -> dict[str, str]:
    val_label_mapping: dict[str, str] = {}
    parser = LexborHTMLParser(html, is_fragment=True)
    items = parser.css(".resources_filter-item")
    for item in items:
        input_el: LexborNode | None = item.css_first("input")
        label_el: LexborNode | None = item.css_first("label")
        if not input_el or not label_el:
            continue
        value = input_el.attributes.get("value", None)
        if not value:
            continue
        val_label_mapping[value] = label_el.text(strip=True, skip_empty=True)
    return val_label_mapping
