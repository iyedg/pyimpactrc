from collections.abc import Sequence
from json import JSONDecodeError

import httpx
from selectolax.lexbor import LexborHTMLParser, LexborNode

from . import __version__
from ._types import (
    DefaultResourceFilter,
    ResourceCategory,
    ResourceCenterActions,
    ResourceFilter,
    ResourceOrder,
)


class IMPACTRCClient:
    def __init__(
        self,
        contact_email: str,
        contact_url: str | None = None,
        headers: httpx.Headers | dict[str, str] | None = None,
    ) -> None:
        self.ajax_endpoint = (
            "https://www.impact-initiatives.org/wp-admin/admin-ajax.php"
        )
        contact = f"+{contact_url}; {contact_email}" if contact_url else contact_email
        self.default_user_agent = f"pyimpactrc/{__version__} ({contact})"
        self.headers = httpx.Headers(headers)
        self.headers["User-Agent"] = self.default_user_agent

        self._httpx_client = httpx.Client(headers=self.headers)

    def build_form(
        self,
        action: ResourceCenterActions = "screen_resources",
        keywords: str = "",
        category: Sequence[ResourceCategory] = ("information_products", "data_methods"),
        date_range: str = "",
        collection_date_range: str = "",
        n_items: int = 1,
        order: ResourceOrder = "latest",
        filter: DefaultResourceFilter | Sequence[ResourceFilter] = "category",
    ) -> dict[str, str | int | Sequence[str] | None]:
        return {
            "action": action,
            "args[limit]": n_items,
            "args[filter][]": filter,
            "args[category][]": list(category),
        }

    def get_screen_filters(self):
        action: ResourceCenterActions = "screen_filters"

        data = self.build_form(
            action=action,
            filter=[
                "location",
                "cluster",
                "programme",
                "language",
                "type",
            ],
        )

        response: httpx.Response = self._httpx_client.post(
            self.ajax_endpoint, data=data, headers=self.headers
        )
        response.raise_for_status()
        screen_filters = {}

        response_content: dict = response.json()
        for k, v in response_content.items():
            val_label_mapping = _parse_filter_items(v)
            screen_filters[k] = val_label_mapping
        return screen_filters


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


if __name__ == "__main__":
    client = IMPACTRCClient("", "")
    from pprint import pprint as print

    print(client.get_screen_filters())
