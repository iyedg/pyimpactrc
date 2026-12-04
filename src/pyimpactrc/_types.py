from typing import Literal

ResourceCenterActions = Literal[
    "screen_resources", "screen_filters_stats", "screen_filters", "download_views"
]

ResourceCategory = Literal["information_products", "data_methods"]

ResourceFilter = Literal["location", "cluster", "programme", "language", "type"]

# Not part of resource filters but goes in the same parameter.
DefaultResourceFilter = Literal["category"]

ResourceOrder = Literal["downloads", "relevance", "oldest", "latest"]
