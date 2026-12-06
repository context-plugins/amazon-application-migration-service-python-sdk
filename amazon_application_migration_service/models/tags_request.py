from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """Tag resource by Tags."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
