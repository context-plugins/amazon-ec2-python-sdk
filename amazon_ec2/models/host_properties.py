from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HostProperties(SdkBaseModel):
    cores: Optional[int] = Field(default=UNSET, alias="Cores")
    """The number of cores on the Dedicated Host."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type supported by the Dedicated Host. For example, m5.large. If the host supports multiple instance
    types, no instanceType is returned."""

    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """The instance family supported by the Dedicated Host. For example, m5."""

    sockets: Optional[int] = Field(default=UNSET, alias="Sockets")
    """The number of sockets on the Dedicated Host."""

    total_v_cpus: Optional[int] = Field(default=UNSET, alias="TotalVCpus")
    """The total number of vCPUs on the Dedicated Host."""


class HostPropertiesDict(TypedDict):
    cores: NotRequired[int]
    instance_type: NotRequired[str]
    instance_family: NotRequired[str]
    sockets: NotRequired[int]
    total_v_cpus: NotRequired[int]
