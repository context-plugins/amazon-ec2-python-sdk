from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DnsServersOptionsModifyStructure(SdkBaseModel):
    custom_dns_servers: Optional[list[str]] = Field(default=UNSET, alias="CustomDnsServers")
    """The IPv4 address range, in CIDR notation, of the DNS servers to be used. You can specify up to two DNS servers.
    Ensure that the DNS servers can be reached by the clients. The specified values overwrite the existing values."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether DNS servers should be used. Specify False to delete the existing DNS servers."""


class DnsServersOptionsModifyStructureDict(TypedDict):
    custom_dns_servers: NotRequired[list[str]]
    enabled: NotRequired[bool]
