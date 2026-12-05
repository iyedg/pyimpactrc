from collections.abc import Sequence
from datetime import date

import httpx

from . import __version__
from ._types import (
    DefaultResourceFilter,
    ResourceCategory,
    ResourceCenterActions,
    ResourceFilter,
    ResourceOrder,
    ResourcePayload,
)
from .helpers import _format_date_range
from .parsers import _parse_filter_items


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

    def _build_payload(
        self,
        action: ResourceCenterActions = "screen_resources",
        keywords: str = "",
        category: Sequence[ResourceCategory] = ("information_products", "data_methods"),
        publication_date_range: tuple[date, date] | None = None,
        collection_date_range: tuple[date, date] | None = None,
        n_items: int = 1,
        page: int = 1,
        order: ResourceOrder = "latest",
        filter: DefaultResourceFilter | Sequence[ResourceFilter] = "category",
    ) -> ResourcePayload:
        if page < 1:
            raise ValueError(f"page must be >= 1, got {page}")
        if n_items < 1:
            raise ValueError(f"n_items must be >= 1, got {n_items}")

        payload: ResourcePayload = {
            "action": action,
            "args[page]": page,
            "args[limit]": n_items,
            "args[filter][]": filter,
            "args[category][]": list(category),
            "args[keywords]": keywords,
            "args[order]": order,
        }

        if publication_date_range:
            payload["args[date_range]"] = _format_date_range(
                start_date=publication_date_range[0],
                end_date=publication_date_range[1],
            )
        if collection_date_range:
            payload["args[collection_date_range]"] = _format_date_range(
                start_date=collection_date_range[0],
                end_date=collection_date_range[1],
            )

        return payload

    def get_screen_filters(self):
        action: ResourceCenterActions = "screen_filters"

        data = self._build_payload(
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


if __name__ == "__main__":
    client = IMPACTRCClient("", "")
    from pprint import pprint as print

    print(client.get_screen_filters())
