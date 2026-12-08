from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SendSshPublicKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SendSshPublicKeyError:
    def map(self, status_code: int, content: bytes) -> SendSshPublicKeyErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


send_ssh_public_key_error_mapper: Final[ErrorMapper[SendSshPublicKeyErrorBody]] = _SendSshPublicKeyError()
