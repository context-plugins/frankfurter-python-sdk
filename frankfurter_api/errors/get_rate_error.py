from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.not_found_model import NotFoundModel
from ..models.service_unavailable_model import ServiceUnavailableModel
from ..models.unprocessable_entity_model import UnprocessableEntityModel

GetRateErrorBody: TypeAlias = NotFoundModel | UnprocessableEntityModel | ServiceUnavailableModel | RawError


@dataclass(frozen=True, slots=True)
class _GetRateError:
    def map(self, status_code: int, content: bytes) -> GetRateErrorBody:
        match status_code:
            case 404:
                return decode_json[NotFoundModel](content)
            case 422:
                return decode_json[UnprocessableEntityModel](content)
            case 503:
                return decode_json[ServiceUnavailableModel](content)
            case _:
                return RawError(status_code, content)


get_rate_error_mapper: Final[ErrorMapper[GetRateErrorBody]] = _GetRateError()
