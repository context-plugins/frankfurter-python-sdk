from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnprocessableEntityModel(SdkBaseModel):
    message: Optional[str] = UNSET


class UnprocessableEntityModelDict(TypedDict):
    message: NotRequired[str]
