from collections.abc import Sequence
from typing import Literal, NotRequired, TypedDict

ResourceCenterActions = Literal[
    "screen_resources", "screen_filters_stats", "screen_filters", "download_views"
]

ResourceCategory = Literal["information_products", "data_methods"]

ResourceFilter = Literal["location", "cluster", "programme", "language", "type"]

# Not part of resource filters but goes in the same parameter.
DefaultResourceFilter = Literal["category"]

ResourceOrder = Literal["downloads", "relevance", "oldest", "latest"]

ResourcePayload = TypedDict(
    "ResourcePayload",
    {
        "action": ResourceCenterActions,
        "args[page]": int,
        "args[limit]": int,
        "args[filter][]": DefaultResourceFilter | Sequence[ResourceFilter],
        "args[category][]": list[ResourceCategory],
        "args[keywords]": str | None,
        "args[order]": ResourceOrder,
        "args[date_range]": NotRequired[str],
        "args[collection_date_range]": NotRequired[str],
    },
)
