from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nested_virtualization_modify_instance_cpu_options_result import (
    NestedVirtualizationModifyInstanceCpuOptionsResultOrStr,
)


class ModifyInstanceCpuOptionsResult(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance that was updated."""

    core_count: Optional[int] = Field(default=UNSET, alias="CoreCount")
    """The number of CPU cores that are running for the specified instance after the update."""

    threads_per_core: Optional[int] = Field(default=UNSET, alias="ThreadsPerCore")
    """The number of threads that are running per CPU core for the specified instance after the update."""

    nested_virtualization: Optional[NestedVirtualizationModifyInstanceCpuOptionsResultOrStr] = Field(
        default=UNSET, alias="NestedVirtualization"
    )
    """Indicates whether nested virtualization has been enabled or disabled."""


class ModifyInstanceCpuOptionsResultDict(TypedDict):
    instance_id: NotRequired[str]
    core_count: NotRequired[int]
    threads_per_core: NotRequired[int]
    nested_virtualization: NotRequired[NestedVirtualizationModifyInstanceCpuOptionsResultOrStr]
