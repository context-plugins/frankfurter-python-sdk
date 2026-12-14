from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotFoundModel(SdkBaseModel):
    message: Optional[str] = UNSET


class NotFoundModelDict(TypedDict):
    message: NotRequired[str]
