from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nested_virtualization_variant_wunngx import NestedVirtualizationVariantWunngxOrStr


class ActionModifyInstanceCpuOptionsRequest(SdkBaseModel):
    action: Literal["ModifyInstanceCpuOptions"] = Field(default="ModifyInstanceCpuOptions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance to update."""

    core_count: Optional[int] = Field(default=UNSET, alias="CoreCount")
    """The number of CPU cores to activate for the specified instance."""

    threads_per_core: Optional[int] = Field(default=UNSET, alias="ThreadsPerCore")
    """The number of threads to run for each CPU core."""

    nested_virtualization: Optional[NestedVirtualizationVariantWunngxOrStr] = Field(
        default=UNSET, alias="NestedVirtualization"
    )
    """Indicates whether to enable or disable nested virtualization for the instance. When nested virtualization is
    enabled, Virtual Secure Mode (VSM) is automatically disabled for the instance."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyInstanceCpuOptionsRequestDict(TypedDict):
    action: Literal["ModifyInstanceCpuOptions"]
    version: Literal["2016-11-15"]
    instance_id: str
    core_count: NotRequired[int]
    threads_per_core: NotRequired[int]
    nested_virtualization: NotRequired[NestedVirtualizationVariantWunngxOrStr]
    dry_run: NotRequired[bool]
