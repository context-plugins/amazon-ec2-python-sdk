from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_describe_instance_status_request import (
    ActionDescribeInstanceStatusRequest,
    ActionDescribeInstanceStatusRequestDict,
)
from ..models.action_describe_instances_request import (
    ActionDescribeInstancesRequest,
    ActionDescribeInstancesRequestDict,
)
from ..models.action_import_instance_request import ActionImportInstanceRequest, ActionImportInstanceRequestDict
from ..models.action_reboot_instances_request import ActionRebootInstancesRequest, ActionRebootInstancesRequestDict
from ..models.action_run_instances_request import ActionRunInstancesRequest, ActionRunInstancesRequestDict
from ..models.action_start_instances_request import ActionStartInstancesRequest, ActionStartInstancesRequestDict
from ..models.action_stop_instances_request import ActionStopInstancesRequest, ActionStopInstancesRequestDict
from ..models.action_terminate_instances_request import (
    ActionTerminateInstancesRequest,
    ActionTerminateInstancesRequestDict,
)
from ..server.server import Server


class Instances:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstancesWithRawResponse(client, server, auth)

    def describe_instance_status(
        self,
        body: ActionDescribeInstanceStatusRequest | ActionDescribeInstanceStatusRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status of the specified instances or all of your instances. By default, only running instances
        are described, unless you specifically indicate to return the status of all instances. Instance status includes
        the following components: Status checks - Amazon EC2 performs status checks on running EC2 instances to identify
        hardware and software issues. For more information, see Status checks for your instances and Troubleshoot
        instances with failed status checks in the Amazon EC2 User Guide. Application status checks - Amazon EC2 reports
        application-level health status for instances, indicating whether applications running on the instance are
        functioning properly. Scheduled events - Amazon EC2 can schedule events (such as reboot, stop, or terminate) for
        your instances related to hardware issues, software updates, or system maintenance. For more information, see
        Scheduled events for your instances in the Amazon EC2 User Guide. Instance state - You can manage your instances
        from the moment you launch them through their termination. For more information, see Instance lifecycle in the
        Amazon EC2 User Guide. The Amazon EC2 API follows an eventual consistency model. This means t

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_instance_status(body, request_options=request_options))

    def describe_instances(
        self,
        body: ActionDescribeInstancesRequest | ActionDescribeInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified instances or all instances. If you specify instance IDs, the output includes
        information for only the specified instances. If you specify filters, the output includes information for only
        those instances that meet the filter criteria. If you do not specify instance IDs or filters, the output
        includes information for all instances, which can affect performance. We recommend that you use pagination to
        ensure that the operation returns quickly and successfully. The response includes SQL license exemption status
        information for instances registered with the SQL LE service, providing visibility into license exemption
        configuration and status. If you specify an instance ID that is not valid, an error is returned. If you specify
        an instance that you do not own, it is not included in the output. Recently terminated instances might appear in
        the returned results. This interval is usually less than one hour. If you describe instances in the rare case
        where an Availability Zone is experiencing a service disruption and you specify instance IDs that are in the
        affected zone, or do not specify any instance IDs at all, the call fails. If you describe instances and specify

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_instances(body, request_options=request_options))

    def import_instance(
        self,
        body: ActionImportInstanceRequest | ActionImportInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """We recommend that you use the ImportImage API instead. For more information, see Importing a VM as an image
        using VM Import/Export in the VM Import/Export User Guide. Creates an import instance task using metadata from
        the specified disk image. This API action supports only single-volume VMs. To import multi-volume VMs, use
        ImportImage instead. For information about the import manifest referenced by this API action, see VM Import
        Manifest. This API action is not supported by the Command Line Interface (CLI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_instance(body, request_options=request_options))

    def reboot_instances(
        self,
        body: ActionRebootInstancesRequest | ActionRebootInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a reboot of the specified instances. This operation is asynchronous; it only queues a request to
        reboot the specified instances. The operation succeeds if the instances are valid and belong to you. Requests to
        reboot terminated instances are ignored. If an instance does not cleanly shut down within a few minutes, Amazon
        EC2 performs a hard reboot. For more information about troubleshooting, see Troubleshoot an unreachable instance
        in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reboot_instances(body, request_options=request_options))

    def run_instances(
        self,
        body: ActionRunInstancesRequest | ActionRunInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Launches the specified number of instances using an AMI for which you have permissions. You can specify a
        number of options, or leave the default options. The following rules apply: If you don't specify a subnet ID, we
        choose a default subnet from your default VPC for you. If you don't have a default VPC, you must specify a
        subnet ID in the request. All instances have a network interface with a primary private IPv4 address. If you
        don't specify this address, we choose one from the IPv4 range of your subnet. Not all instance types support
        IPv6 addresses. For more information, see Instance types. If you don't specify a security group ID, we use the
        default security group for the VPC. For more information, see Security groups. If any of the AMIs have a product
        code attached for which the user has not subscribed, the request fails. You can create a launch template, which
        is a resource that contains the parameters to launch an instance. When you launch an instance using
        RunInstances, you can specify the launch template instead of specifying the launch parameters. To ensure faster
        instance launches, break up large requests into smaller batches. For example, create five separate launch re

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.run_instances(body, request_options=request_options))

    def start_instances(
        self,
        body: ActionStartInstancesRequest | ActionStartInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts an Amazon EBS-backed instance that you've previously stopped. Instances that use Amazon EBS volumes as
        their root devices can be quickly stopped and started. When an instance is stopped, the compute resources are
        released and you are not billed for instance usage. However, your root partition Amazon EBS volume remains and
        continues to persist your data, and you are charged for Amazon EBS volume usage. You can restart your instance
        at any time. Every time you start your instance, Amazon EC2 charges a one-minute minimum for instance usage, and
        thereafter charges per second for instance usage. Before stopping an instance, make sure it is in a state from
        which it can be restarted. Stopping an instance does not preserve data stored in RAM. Performing this operation
        on an instance that uses an instance store as its root device returns an error. If you attempt to start a T3
        instance with host tenancy and the unlimited CPU credit option, the request fails. The unlimited CPU credit
        option is not supported on Dedicated Hosts. Before you start the instance, either change its CPU credit option
        to standard, or change its tenancy to default or dedicated. For more information, see Stop and

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_instances(body, request_options=request_options))

    def stop_instances(
        self,
        body: ActionStopInstancesRequest | ActionStopInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an Amazon EBS-backed instance. You can restart your instance at any time using the StartInstances API.
        For more information, see Stop and start Amazon EC2 instances in the Amazon EC2 User Guide. When you stop or
        hibernate an instance, we shut it down. By default, this includes a graceful operating system (OS) shutdown. To
        bypass the graceful shutdown, use the skipOsShutdown parameter; however, this might risk data integrity. You can
        use the StopInstances operation together with the Hibernate parameter to hibernate an instance if the instance
        is enabled for hibernation and meets the hibernation prerequisites. Stopping an instance doesn't preserve data
        stored in RAM, while hibernation does. If hibernation fails, a normal shutdown occurs. For more information, see
        Hibernate your Amazon EC2 instance in the Amazon EC2 User Guide. If your instance appears stuck in the stopping
        state, there might be an issue with the underlying host computer. You can use the StopInstances operation
        together with the Force parameter to force stop your instance. For more information, see Troubleshoot Amazon EC2
        instance stop issues in the Amazon EC2 User Guide. Stopping and hibernating an instance dif

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_instances(body, request_options=request_options))

    def terminate_instances(
        self,
        body: ActionTerminateInstancesRequest | ActionTerminateInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Terminates (deletes) the specified instances. This operation is idempotent; if you terminate an instance more
        than once, each call succeeds. Terminating an instance is permanent and irreversible. After you terminate an
        instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS volumes that are
        configured to be deleted on termination are also permanently deleted and can't be recovered. All data stored on
        instance store volumes is permanently lost. For more information, see How instance termination works. Before you
        terminate an instance, ensure that you have backed up all data that you need to retain after the termination to
        persistent storage. If you specify multiple instances and the request fails (for example, because of a single
        incorrect instance ID), none of the instances are terminated. If you terminate multiple instances across
        multiple Availability Zones, and one or more of the specified instances are enabled for termination protection,
        the request fails with the following results: The specified instances that are in the same Availability Zone as
        the protected instance are not terminated. The specified instances that are in different Avail

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.terminate_instances(body, request_options=request_options))

    @property
    def with_raw_response(self) -> InstancesWithRawResponse:
        return self._with_raw_response


class AsyncInstances:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstancesWithRawResponse(client, server, auth)

    async def describe_instance_status(
        self,
        body: ActionDescribeInstanceStatusRequest | ActionDescribeInstanceStatusRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status of the specified instances or all of your instances. By default, only running instances
        are described, unless you specifically indicate to return the status of all instances. Instance status includes
        the following components: Status checks - Amazon EC2 performs status checks on running EC2 instances to identify
        hardware and software issues. For more information, see Status checks for your instances and Troubleshoot
        instances with failed status checks in the Amazon EC2 User Guide. Application status checks - Amazon EC2 reports
        application-level health status for instances, indicating whether applications running on the instance are
        functioning properly. Scheduled events - Amazon EC2 can schedule events (such as reboot, stop, or terminate) for
        your instances related to hardware issues, software updates, or system maintenance. For more information, see
        Scheduled events for your instances in the Amazon EC2 User Guide. Instance state - You can manage your instances
        from the moment you launch them through their termination. For more information, see Instance lifecycle in the
        Amazon EC2 User Guide. The Amazon EC2 API follows an eventual consistency model. This means t

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_instance_status(body, request_options=request_options))

    async def describe_instances(
        self,
        body: ActionDescribeInstancesRequest | ActionDescribeInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified instances or all instances. If you specify instance IDs, the output includes
        information for only the specified instances. If you specify filters, the output includes information for only
        those instances that meet the filter criteria. If you do not specify instance IDs or filters, the output
        includes information for all instances, which can affect performance. We recommend that you use pagination to
        ensure that the operation returns quickly and successfully. The response includes SQL license exemption status
        information for instances registered with the SQL LE service, providing visibility into license exemption
        configuration and status. If you specify an instance ID that is not valid, an error is returned. If you specify
        an instance that you do not own, it is not included in the output. Recently terminated instances might appear in
        the returned results. This interval is usually less than one hour. If you describe instances in the rare case
        where an Availability Zone is experiencing a service disruption and you specify instance IDs that are in the
        affected zone, or do not specify any instance IDs at all, the call fails. If you describe instances and specify

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_instances(body, request_options=request_options))

    async def import_instance(
        self,
        body: ActionImportInstanceRequest | ActionImportInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """We recommend that you use the ImportImage API instead. For more information, see Importing a VM as an image
        using VM Import/Export in the VM Import/Export User Guide. Creates an import instance task using metadata from
        the specified disk image. This API action supports only single-volume VMs. To import multi-volume VMs, use
        ImportImage instead. For information about the import manifest referenced by this API action, see VM Import
        Manifest. This API action is not supported by the Command Line Interface (CLI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.import_instance(body, request_options=request_options))

    async def reboot_instances(
        self,
        body: ActionRebootInstancesRequest | ActionRebootInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a reboot of the specified instances. This operation is asynchronous; it only queues a request to
        reboot the specified instances. The operation succeeds if the instances are valid and belong to you. Requests to
        reboot terminated instances are ignored. If an instance does not cleanly shut down within a few minutes, Amazon
        EC2 performs a hard reboot. For more information about troubleshooting, see Troubleshoot an unreachable instance
        in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reboot_instances(body, request_options=request_options))

    async def run_instances(
        self,
        body: ActionRunInstancesRequest | ActionRunInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Launches the specified number of instances using an AMI for which you have permissions. You can specify a
        number of options, or leave the default options. The following rules apply: If you don't specify a subnet ID, we
        choose a default subnet from your default VPC for you. If you don't have a default VPC, you must specify a
        subnet ID in the request. All instances have a network interface with a primary private IPv4 address. If you
        don't specify this address, we choose one from the IPv4 range of your subnet. Not all instance types support
        IPv6 addresses. For more information, see Instance types. If you don't specify a security group ID, we use the
        default security group for the VPC. For more information, see Security groups. If any of the AMIs have a product
        code attached for which the user has not subscribed, the request fails. You can create a launch template, which
        is a resource that contains the parameters to launch an instance. When you launch an instance using
        RunInstances, you can specify the launch template instead of specifying the launch parameters. To ensure faster
        instance launches, break up large requests into smaller batches. For example, create five separate launch re

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.run_instances(body, request_options=request_options))

    async def start_instances(
        self,
        body: ActionStartInstancesRequest | ActionStartInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts an Amazon EBS-backed instance that you've previously stopped. Instances that use Amazon EBS volumes as
        their root devices can be quickly stopped and started. When an instance is stopped, the compute resources are
        released and you are not billed for instance usage. However, your root partition Amazon EBS volume remains and
        continues to persist your data, and you are charged for Amazon EBS volume usage. You can restart your instance
        at any time. Every time you start your instance, Amazon EC2 charges a one-minute minimum for instance usage, and
        thereafter charges per second for instance usage. Before stopping an instance, make sure it is in a state from
        which it can be restarted. Stopping an instance does not preserve data stored in RAM. Performing this operation
        on an instance that uses an instance store as its root device returns an error. If you attempt to start a T3
        instance with host tenancy and the unlimited CPU credit option, the request fails. The unlimited CPU credit
        option is not supported on Dedicated Hosts. Before you start the instance, either change its CPU credit option
        to standard, or change its tenancy to default or dedicated. For more information, see Stop and

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_instances(body, request_options=request_options))

    async def stop_instances(
        self,
        body: ActionStopInstancesRequest | ActionStopInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops an Amazon EBS-backed instance. You can restart your instance at any time using the StartInstances API.
        For more information, see Stop and start Amazon EC2 instances in the Amazon EC2 User Guide. When you stop or
        hibernate an instance, we shut it down. By default, this includes a graceful operating system (OS) shutdown. To
        bypass the graceful shutdown, use the skipOsShutdown parameter; however, this might risk data integrity. You can
        use the StopInstances operation together with the Hibernate parameter to hibernate an instance if the instance
        is enabled for hibernation and meets the hibernation prerequisites. Stopping an instance doesn't preserve data
        stored in RAM, while hibernation does. If hibernation fails, a normal shutdown occurs. For more information, see
        Hibernate your Amazon EC2 instance in the Amazon EC2 User Guide. If your instance appears stuck in the stopping
        state, there might be an issue with the underlying host computer. You can use the StopInstances operation
        together with the Force parameter to force stop your instance. For more information, see Troubleshoot Amazon EC2
        instance stop issues in the Amazon EC2 User Guide. Stopping and hibernating an instance dif

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_instances(body, request_options=request_options))

    async def terminate_instances(
        self,
        body: ActionTerminateInstancesRequest | ActionTerminateInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Terminates (deletes) the specified instances. This operation is idempotent; if you terminate an instance more
        than once, each call succeeds. Terminating an instance is permanent and irreversible. After you terminate an
        instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS volumes that are
        configured to be deleted on termination are also permanently deleted and can't be recovered. All data stored on
        instance store volumes is permanently lost. For more information, see How instance termination works. Before you
        terminate an instance, ensure that you have backed up all data that you need to retain after the termination to
        persistent storage. If you specify multiple instances and the request fails (for example, because of a single
        incorrect instance ID), none of the instances are terminated. If you terminate multiple instances across
        multiple Availability Zones, and one or more of the specified instances are enabled for termination protection,
        the request fails with the following results: The specified instances that are in the same Availability Zone as
        the protected instance are not terminated. The specified instances that are in different Avail

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.terminate_instances(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInstancesWithRawResponse:
        return self._with_raw_response


class InstancesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_instance_status(
        self,
        body: ActionDescribeInstanceStatusRequest | ActionDescribeInstanceStatusRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the status of the specified instances or all of your instances. By default, only running instances
        are described, unless you specifically indicate to return the status of all instances. Instance status includes
        the following components: Status checks - Amazon EC2 performs status checks on running EC2 instances to identify
        hardware and software issues. For more information, see Status checks for your instances and Troubleshoot
        instances with failed status checks in the Amazon EC2 User Guide. Application status checks - Amazon EC2 reports
        application-level health status for instances, indicating whether applications running on the instance are
        functioning properly. Scheduled events - Amazon EC2 can schedule events (such as reboot, stop, or terminate) for
        your instances related to hardware issues, software updates, or system maintenance. For more information, see
        Scheduled events for your instances in the Amazon EC2 User Guide. Instance state - You can manage your instances
        from the moment you launch them through their termination. For more information, see Instance lifecycle in the
        Amazon EC2 User Guide. The Amazon EC2 API follows an eventual consistency model. This means t

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceStatus"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceStatusRequest | ActionDescribeInstanceStatusRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_instances(
        self,
        body: ActionDescribeInstancesRequest | ActionDescribeInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified instances or all instances. If you specify instance IDs, the output includes
        information for only the specified instances. If you specify filters, the output includes information for only
        those instances that meet the filter criteria. If you do not specify instance IDs or filters, the output
        includes information for all instances, which can affect performance. We recommend that you use pagination to
        ensure that the operation returns quickly and successfully. The response includes SQL license exemption status
        information for instances registered with the SQL LE service, providing visibility into license exemption
        configuration and status. If you specify an instance ID that is not valid, an error is returned. If you specify
        an instance that you do not own, it is not included in the output. Recently terminated instances might appear in
        the returned results. This interval is usually less than one hour. If you describe instances in the rare case
        where an Availability Zone is experiencing a service disruption and you specify instance IDs that are in the
        affected zone, or do not specify any instance IDs at all, the call fails. If you describe instances and specify

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeInstancesRequest | ActionDescribeInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def import_instance(
        self,
        body: ActionImportInstanceRequest | ActionImportInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """We recommend that you use the ImportImage API instead. For more information, see Importing a VM as an image
        using VM Import/Export in the VM Import/Export User Guide. Creates an import instance task using metadata from
        the specified disk image. This API action supports only single-volume VMs. To import multi-volume VMs, use
        ImportImage instead. For information about the import manifest referenced by this API action, see VM Import
        Manifest. This API action is not supported by the Command Line Interface (CLI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportInstanceRequest | ActionImportInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reboot_instances(
        self,
        body: ActionRebootInstancesRequest | ActionRebootInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Requests a reboot of the specified instances. This operation is asynchronous; it only queues a request to
        reboot the specified instances. The operation succeeds if the instances are valid and belong to you. Requests to
        reboot terminated instances are ignored. If an instance does not cleanly shut down within a few minutes, Amazon
        EC2 performs a hard reboot. For more information about troubleshooting, see Troubleshoot an unreachable instance
        in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRebootInstancesRequest | ActionRebootInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def run_instances(
        self,
        body: ActionRunInstancesRequest | ActionRunInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Launches the specified number of instances using an AMI for which you have permissions. You can specify a
        number of options, or leave the default options. The following rules apply: If you don't specify a subnet ID, we
        choose a default subnet from your default VPC for you. If you don't have a default VPC, you must specify a
        subnet ID in the request. All instances have a network interface with a primary private IPv4 address. If you
        don't specify this address, we choose one from the IPv4 range of your subnet. Not all instance types support
        IPv6 addresses. For more information, see Instance types. If you don't specify a security group ID, we use the
        default security group for the VPC. For more information, see Security groups. If any of the AMIs have a product
        code attached for which the user has not subscribed, the request fails. You can create a launch template, which
        is a resource that contains the parameters to launch an instance. When you launch an instance using
        RunInstances, you can specify the launch template instead of specifying the launch parameters. To ensure faster
        instance launches, break up large requests into smaller batches. For example, create five separate launch re

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RunInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRunInstancesRequest | ActionRunInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def start_instances(
        self,
        body: ActionStartInstancesRequest | ActionStartInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Starts an Amazon EBS-backed instance that you've previously stopped. Instances that use Amazon EBS volumes as
        their root devices can be quickly stopped and started. When an instance is stopped, the compute resources are
        released and you are not billed for instance usage. However, your root partition Amazon EBS volume remains and
        continues to persist your data, and you are charged for Amazon EBS volume usage. You can restart your instance
        at any time. Every time you start your instance, Amazon EC2 charges a one-minute minimum for instance usage, and
        thereafter charges per second for instance usage. Before stopping an instance, make sure it is in a state from
        which it can be restarted. Stopping an instance does not preserve data stored in RAM. Performing this operation
        on an instance that uses an instance store as its root device returns an error. If you attempt to start a T3
        instance with host tenancy and the unlimited CPU credit option, the request fails. The unlimited CPU credit
        option is not supported on Dedicated Hosts. Before you start the instance, either change its CPU credit option
        to standard, or change its tenancy to default or dedicated. For more information, see Stop and

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStartInstancesRequest | ActionStartInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def stop_instances(
        self,
        body: ActionStopInstancesRequest | ActionStopInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Stops an Amazon EBS-backed instance. You can restart your instance at any time using the StartInstances API.
        For more information, see Stop and start Amazon EC2 instances in the Amazon EC2 User Guide. When you stop or
        hibernate an instance, we shut it down. By default, this includes a graceful operating system (OS) shutdown. To
        bypass the graceful shutdown, use the skipOsShutdown parameter; however, this might risk data integrity. You can
        use the StopInstances operation together with the Hibernate parameter to hibernate an instance if the instance
        is enabled for hibernation and meets the hibernation prerequisites. Stopping an instance doesn't preserve data
        stored in RAM, while hibernation does. If hibernation fails, a normal shutdown occurs. For more information, see
        Hibernate your Amazon EC2 instance in the Amazon EC2 User Guide. If your instance appears stuck in the stopping
        state, there might be an issue with the underlying host computer. You can use the StopInstances operation
        together with the Force parameter to force stop your instance. For more information, see Troubleshoot Amazon EC2
        instance stop issues in the Amazon EC2 User Guide. Stopping and hibernating an instance dif

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStopInstancesRequest | ActionStopInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def terminate_instances(
        self,
        body: ActionTerminateInstancesRequest | ActionTerminateInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Terminates (deletes) the specified instances. This operation is idempotent; if you terminate an instance more
        than once, each call succeeds. Terminating an instance is permanent and irreversible. After you terminate an
        instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS volumes that are
        configured to be deleted on termination are also permanently deleted and can't be recovered. All data stored on
        instance store volumes is permanently lost. For more information, see How instance termination works. Before you
        terminate an instance, ensure that you have backed up all data that you need to retain after the termination to
        persistent storage. If you specify multiple instances and the request fails (for example, because of a single
        incorrect instance ID), none of the instances are terminated. If you terminate multiple instances across
        multiple Availability Zones, and one or more of the specified instances are enabled for termination protection,
        the request fails with the following results: The specified instances that are in the same Availability Zone as
        the protected instance are not terminated. The specified instances that are in different Avail

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TerminateInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTerminateInstancesRequest | ActionTerminateInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncInstancesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_instance_status(
        self,
        body: ActionDescribeInstanceStatusRequest | ActionDescribeInstanceStatusRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the status of the specified instances or all of your instances. By default, only running instances
        are described, unless you specifically indicate to return the status of all instances. Instance status includes
        the following components: Status checks - Amazon EC2 performs status checks on running EC2 instances to identify
        hardware and software issues. For more information, see Status checks for your instances and Troubleshoot
        instances with failed status checks in the Amazon EC2 User Guide. Application status checks - Amazon EC2 reports
        application-level health status for instances, indicating whether applications running on the instance are
        functioning properly. Scheduled events - Amazon EC2 can schedule events (such as reboot, stop, or terminate) for
        your instances related to hardware issues, software updates, or system maintenance. For more information, see
        Scheduled events for your instances in the Amazon EC2 User Guide. Instance state - You can manage your instances
        from the moment you launch them through their termination. For more information, see Instance lifecycle in the
        Amazon EC2 User Guide. The Amazon EC2 API follows an eventual consistency model. This means t

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceStatus"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceStatusRequest | ActionDescribeInstanceStatusRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_instances(
        self,
        body: ActionDescribeInstancesRequest | ActionDescribeInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified instances or all instances. If you specify instance IDs, the output includes
        information for only the specified instances. If you specify filters, the output includes information for only
        those instances that meet the filter criteria. If you do not specify instance IDs or filters, the output
        includes information for all instances, which can affect performance. We recommend that you use pagination to
        ensure that the operation returns quickly and successfully. The response includes SQL license exemption status
        information for instances registered with the SQL LE service, providing visibility into license exemption
        configuration and status. If you specify an instance ID that is not valid, an error is returned. If you specify
        an instance that you do not own, it is not included in the output. Recently terminated instances might appear in
        the returned results. This interval is usually less than one hour. If you describe instances in the rare case
        where an Availability Zone is experiencing a service disruption and you specify instance IDs that are in the
        affected zone, or do not specify any instance IDs at all, the call fails. If you describe instances and specify

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeInstancesRequest | ActionDescribeInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def import_instance(
        self,
        body: ActionImportInstanceRequest | ActionImportInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """We recommend that you use the ImportImage API instead. For more information, see Importing a VM as an image
        using VM Import/Export in the VM Import/Export User Guide. Creates an import instance task using metadata from
        the specified disk image. This API action supports only single-volume VMs. To import multi-volume VMs, use
        ImportImage instead. For information about the import manifest referenced by this API action, see VM Import
        Manifest. This API action is not supported by the Command Line Interface (CLI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportInstanceRequest | ActionImportInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reboot_instances(
        self,
        body: ActionRebootInstancesRequest | ActionRebootInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Requests a reboot of the specified instances. This operation is asynchronous; it only queues a request to
        reboot the specified instances. The operation succeeds if the instances are valid and belong to you. Requests to
        reboot terminated instances are ignored. If an instance does not cleanly shut down within a few minutes, Amazon
        EC2 performs a hard reboot. For more information about troubleshooting, see Troubleshoot an unreachable instance
        in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRebootInstancesRequest | ActionRebootInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def run_instances(
        self,
        body: ActionRunInstancesRequest | ActionRunInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Launches the specified number of instances using an AMI for which you have permissions. You can specify a
        number of options, or leave the default options. The following rules apply: If you don't specify a subnet ID, we
        choose a default subnet from your default VPC for you. If you don't have a default VPC, you must specify a
        subnet ID in the request. All instances have a network interface with a primary private IPv4 address. If you
        don't specify this address, we choose one from the IPv4 range of your subnet. Not all instance types support
        IPv6 addresses. For more information, see Instance types. If you don't specify a security group ID, we use the
        default security group for the VPC. For more information, see Security groups. If any of the AMIs have a product
        code attached for which the user has not subscribed, the request fails. You can create a launch template, which
        is a resource that contains the parameters to launch an instance. When you launch an instance using
        RunInstances, you can specify the launch template instead of specifying the launch parameters. To ensure faster
        instance launches, break up large requests into smaller batches. For example, create five separate launch re

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RunInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRunInstancesRequest | ActionRunInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def start_instances(
        self,
        body: ActionStartInstancesRequest | ActionStartInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Starts an Amazon EBS-backed instance that you've previously stopped. Instances that use Amazon EBS volumes as
        their root devices can be quickly stopped and started. When an instance is stopped, the compute resources are
        released and you are not billed for instance usage. However, your root partition Amazon EBS volume remains and
        continues to persist your data, and you are charged for Amazon EBS volume usage. You can restart your instance
        at any time. Every time you start your instance, Amazon EC2 charges a one-minute minimum for instance usage, and
        thereafter charges per second for instance usage. Before stopping an instance, make sure it is in a state from
        which it can be restarted. Stopping an instance does not preserve data stored in RAM. Performing this operation
        on an instance that uses an instance store as its root device returns an error. If you attempt to start a T3
        instance with host tenancy and the unlimited CPU credit option, the request fails. The unlimited CPU credit
        option is not supported on Dedicated Hosts. Before you start the instance, either change its CPU credit option
        to standard, or change its tenancy to default or dedicated. For more information, see Stop and

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStartInstancesRequest | ActionStartInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def stop_instances(
        self,
        body: ActionStopInstancesRequest | ActionStopInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Stops an Amazon EBS-backed instance. You can restart your instance at any time using the StartInstances API.
        For more information, see Stop and start Amazon EC2 instances in the Amazon EC2 User Guide. When you stop or
        hibernate an instance, we shut it down. By default, this includes a graceful operating system (OS) shutdown. To
        bypass the graceful shutdown, use the skipOsShutdown parameter; however, this might risk data integrity. You can
        use the StopInstances operation together with the Hibernate parameter to hibernate an instance if the instance
        is enabled for hibernation and meets the hibernation prerequisites. Stopping an instance doesn't preserve data
        stored in RAM, while hibernation does. If hibernation fails, a normal shutdown occurs. For more information, see
        Hibernate your Amazon EC2 instance in the Amazon EC2 User Guide. If your instance appears stuck in the stopping
        state, there might be an issue with the underlying host computer. You can use the StopInstances operation
        together with the Force parameter to force stop your instance. For more information, see Troubleshoot Amazon EC2
        instance stop issues in the Amazon EC2 User Guide. Stopping and hibernating an instance dif

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StopInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionStopInstancesRequest | ActionStopInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def terminate_instances(
        self,
        body: ActionTerminateInstancesRequest | ActionTerminateInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Terminates (deletes) the specified instances. This operation is idempotent; if you terminate an instance more
        than once, each call succeeds. Terminating an instance is permanent and irreversible. After you terminate an
        instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS volumes that are
        configured to be deleted on termination are also permanently deleted and can't be recovered. All data stored on
        instance store volumes is permanently lost. For more information, see How instance termination works. Before you
        terminate an instance, ensure that you have backed up all data that you need to retain after the termination to
        persistent storage. If you specify multiple instances and the request fails (for example, because of a single
        incorrect instance ID), none of the instances are terminated. If you terminate multiple instances across
        multiple Availability Zones, and one or more of the specified instances are enabled for termination protection,
        the request fails with the following results: The specified instances that are in the same Availability Zone as
        the protected instance are not terminated. The specified instances that are in different Avail

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TerminateInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTerminateInstancesRequest | ActionTerminateInstancesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
