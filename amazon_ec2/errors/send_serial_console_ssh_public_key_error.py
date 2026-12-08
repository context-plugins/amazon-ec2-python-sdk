from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SendSerialConsoleSshPublicKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SendSerialConsoleSshPublicKeyError:
    def map(self, status_code: int, content: bytes) -> SendSerialConsoleSshPublicKeyErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


send_serial_console_ssh_public_key_error_mapper: Final[
    ErrorMapper[SendSerialConsoleSshPublicKeyErrorBody]
] = _SendSerialConsoleSshPublicKeyError()
