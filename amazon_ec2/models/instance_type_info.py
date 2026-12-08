from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_info import EbsInfo, EbsInfoDict
from .enums.hypervisor_amazon_elastic_compute_cloud_operations_api import (
    HypervisorAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.instance_type_variant_zahtdq import InstanceTypeVariantZahtdqOrStr
from .enums.nitro_enclaves_support import NitroEnclavesSupportOrStr
from .enums.nitro_tpm_support import NitroTpmSupportOrStr
from .enums.phc_support import PhcSupportOrStr
from .enums.reboot_migration_support import RebootMigrationSupportOrStr
from .enums.supported_boot_mode import SupportedBootModeOrStr
from .enums.supported_root_device_type import SupportedRootDeviceTypeOrStr
from .enums.supported_usage_class import SupportedUsageClassOrStr
from .enums.supported_virtualization_type import SupportedVirtualizationTypeOrStr
from .fpga_info import FpgaInfo, FpgaInfoDict
from .gpu_info import GpuInfo, GpuInfoDict
from .inference_accelerator_info import InferenceAcceleratorInfo, InferenceAcceleratorInfoDict
from .instance_storage_info import InstanceStorageInfo, InstanceStorageInfoDict
from .media_accelerator_info import MediaAcceleratorInfo, MediaAcceleratorInfoDict
from .memory_info import MemoryInfo, MemoryInfoDict
from .network_info import NetworkInfo, NetworkInfoDict
from .neuron_info import NeuronInfo, NeuronInfoDict
from .nitro_tpm_info import NitroTpmInfo, NitroTpmInfoDict
from .placement_group_info import PlacementGroupInfo, PlacementGroupInfoDict
from .processor_info import ProcessorInfo, ProcessorInfoDict
from .v_cpu_info import VCpuInfo, VCpuInfoDict


class InstanceTypeInfo(SdkBaseModel):
    instance_type: Optional[InstanceTypeVariantZahtdqOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type. For more information, see Instance types in the Amazon EC2 User Guide."""

    current_generation: Optional[bool] = Field(default=UNSET, alias="CurrentGeneration")
    """Indicates whether the instance type is current generation."""

    free_tier_eligible: Optional[bool] = Field(default=UNSET, alias="FreeTierEligible")
    """Indicates whether the instance type is eligible for the free tier."""

    supported_usage_classes: Optional[list[SupportedUsageClassOrStr]] = Field(
        default=UNSET, alias="SupportedUsageClasses"
    )
    """Indicates whether the instance type is offered for spot, On-Demand, or Capacity Blocks."""

    supported_root_device_types: Optional[list[SupportedRootDeviceTypeOrStr]] = Field(
        default=UNSET, alias="SupportedRootDeviceTypes"
    )
    """The supported root device types."""

    supported_virtualization_types: Optional[list[SupportedVirtualizationTypeOrStr]] = Field(
        default=UNSET, alias="SupportedVirtualizationTypes"
    )
    """The supported virtualization types."""

    bare_metal: Optional[bool] = Field(default=UNSET, alias="BareMetal")
    """Indicates whether the instance is a bare metal instance type."""

    hypervisor: Optional[HypervisorAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="Hypervisor"
    )
    """The hypervisor for the instance type."""

    processor_info: Optional[ProcessorInfo] = Field(default=UNSET, alias="ProcessorInfo")
    v_cpu_info: Optional[VCpuInfo] = Field(default=UNSET, alias="VCpuInfo")
    memory_info: Optional[MemoryInfo] = Field(default=UNSET, alias="MemoryInfo")
    instance_storage_supported: Optional[bool] = Field(default=UNSET, alias="InstanceStorageSupported")
    """Indicates whether instance storage is supported."""

    instance_storage_info: Optional[InstanceStorageInfo] = Field(default=UNSET, alias="InstanceStorageInfo")
    ebs_info: Optional[EbsInfo] = Field(default=UNSET, alias="EbsInfo")
    network_info: Optional[NetworkInfo] = Field(default=UNSET, alias="NetworkInfo")
    gpu_info: Optional[GpuInfo] = Field(default=UNSET, alias="GpuInfo")
    fpga_info: Optional[FpgaInfo] = Field(default=UNSET, alias="FpgaInfo")
    placement_group_info: Optional[PlacementGroupInfo] = Field(default=UNSET, alias="PlacementGroupInfo")
    inference_accelerator_info: Optional[InferenceAcceleratorInfo] = Field(
        default=UNSET, alias="InferenceAcceleratorInfo"
    )
    hibernation_supported: Optional[bool] = Field(default=UNSET, alias="HibernationSupported")
    """Indicates whether On-Demand hibernation is supported."""

    burstable_performance_supported: Optional[bool] = Field(default=UNSET, alias="BurstablePerformanceSupported")
    """Indicates whether the instance type is a burstable performance T instance type. For more information, see
    Burstable performance instances."""

    dedicated_hosts_supported: Optional[bool] = Field(default=UNSET, alias="DedicatedHostsSupported")
    """Indicates whether Dedicated Hosts are supported on the instance type."""

    auto_recovery_supported: Optional[bool] = Field(default=UNSET, alias="AutoRecoverySupported")
    """Indicates whether Amazon CloudWatch action based recovery is supported."""

    supported_boot_modes: Optional[list[SupportedBootModeOrStr]] = Field(default=UNSET, alias="SupportedBootModes")
    """The supported boot modes. For more information, see Boot modes in the Amazon EC2 User Guide."""

    nitro_enclaves_support: Optional[NitroEnclavesSupportOrStr] = Field(default=UNSET, alias="NitroEnclavesSupport")
    """Indicates whether Nitro Enclaves is supported."""

    nitro_tpm_support: Optional[NitroTpmSupportOrStr] = Field(default=UNSET, alias="NitroTpmSupport")
    """Indicates whether NitroTPM is supported."""

    nitro_tpm_info: Optional[NitroTpmInfo] = Field(default=UNSET, alias="NitroTpmInfo")
    media_accelerator_info: Optional[MediaAcceleratorInfo] = Field(default=UNSET, alias="MediaAcceleratorInfo")
    neuron_info: Optional[NeuronInfo] = Field(default=UNSET, alias="NeuronInfo")
    phc_support: Optional[PhcSupportOrStr] = Field(default=UNSET, alias="PhcSupport")
    """Indicates whether a local Precision Time Protocol (PTP) hardware clock (PHC) is supported."""

    reboot_migration_support: Optional[RebootMigrationSupportOrStr] = Field(
        default=UNSET, alias="RebootMigrationSupport"
    )
    """Indicates whether reboot migration during a user-initiated reboot is supported for instances that have a
    scheduled system-reboot event. For more information, see Enable or disable reboot migration in the Amazon EC2 User
    Guide."""

    supported_in_region: Optional[bool] = Field(default=UNSET, alias="SupportedInRegion")
    """Indicates whether the instance type is supported in the current Region."""


class InstanceTypeInfoDict(TypedDict):
    instance_type: NotRequired[InstanceTypeVariantZahtdqOrStr]
    current_generation: NotRequired[bool]
    free_tier_eligible: NotRequired[bool]
    supported_usage_classes: NotRequired[list[SupportedUsageClassOrStr]]
    supported_root_device_types: NotRequired[list[SupportedRootDeviceTypeOrStr]]
    supported_virtualization_types: NotRequired[list[SupportedVirtualizationTypeOrStr]]
    bare_metal: NotRequired[bool]
    hypervisor: NotRequired[HypervisorAmazonElasticComputeCloudOperationsApiOrStr]
    processor_info: NotRequired[ProcessorInfoDict]
    v_cpu_info: NotRequired[VCpuInfoDict]
    memory_info: NotRequired[MemoryInfoDict]
    instance_storage_supported: NotRequired[bool]
    instance_storage_info: NotRequired[InstanceStorageInfoDict]
    ebs_info: NotRequired[EbsInfoDict]
    network_info: NotRequired[NetworkInfoDict]
    gpu_info: NotRequired[GpuInfoDict]
    fpga_info: NotRequired[FpgaInfoDict]
    placement_group_info: NotRequired[PlacementGroupInfoDict]
    inference_accelerator_info: NotRequired[InferenceAcceleratorInfoDict]
    hibernation_supported: NotRequired[bool]
    burstable_performance_supported: NotRequired[bool]
    dedicated_hosts_supported: NotRequired[bool]
    auto_recovery_supported: NotRequired[bool]
    supported_boot_modes: NotRequired[list[SupportedBootModeOrStr]]
    nitro_enclaves_support: NotRequired[NitroEnclavesSupportOrStr]
    nitro_tpm_support: NotRequired[NitroTpmSupportOrStr]
    nitro_tpm_info: NotRequired[NitroTpmInfoDict]
    media_accelerator_info: NotRequired[MediaAcceleratorInfoDict]
    neuron_info: NotRequired[NeuronInfoDict]
    phc_support: NotRequired[PhcSupportOrStr]
    reboot_migration_support: NotRequired[RebootMigrationSupportOrStr]
    supported_in_region: NotRequired[bool]
