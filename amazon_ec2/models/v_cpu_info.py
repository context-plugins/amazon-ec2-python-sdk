from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VCpuInfo(SdkBaseModel):
    default_v_cpus: Optional[int] = Field(default=UNSET, alias="DefaultVCpus")
    """The default number of vCPUs for the instance type."""

    default_cores: Optional[int] = Field(default=UNSET, alias="DefaultCores")
    """The default number of cores for the instance type."""

    default_threads_per_core: Optional[int] = Field(default=UNSET, alias="DefaultThreadsPerCore")
    """The default number of threads per core for the instance type."""

    valid_cores: Optional[list[int]] = Field(default=UNSET, alias="ValidCores")
    """The valid number of cores that can be configured for the instance type."""

    valid_threads_per_core: Optional[list[int]] = Field(default=UNSET, alias="ValidThreadsPerCore")
    """The valid number of threads per core that can be configured for the instance type."""


class VCpuInfoDict(TypedDict):
    default_v_cpus: NotRequired[int]
    default_cores: NotRequired[int]
    default_threads_per_core: NotRequired[int]
    valid_cores: NotRequired[list[int]]
    valid_threads_per_core: NotRequired[list[int]]
