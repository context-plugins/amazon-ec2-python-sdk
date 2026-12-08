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
from ..models.action_describe_instance_attribute_request import (
    ActionDescribeInstanceAttributeRequest,
    ActionDescribeInstanceAttributeRequestDict,
)
from ..models.action_modify_instance_attribute_request import (
    ActionModifyInstanceAttributeRequest,
    ActionModifyInstanceAttributeRequestDict,
)
from ..models.action_reset_instance_attribute_request import (
    ActionResetInstanceAttributeRequest,
    ActionResetInstanceAttributeRequestDict,
)
from ..server.server import Server


class InstanceAttributeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstanceAttributeApiWithRawResponse(client, server, auth)

    def describe_instance_attribute(
        self,
        body: ActionDescribeInstanceAttributeRequest | ActionDescribeInstanceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified attribute of the specified instance. You can specify only one attribute at a time.
        Available attributes include SQL license exemption configuration for instances registered with the SQL LE
        service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_instance_attribute(body, request_options=request_options))

    def modify_instance_attribute(
        self,
        body: ActionModifyInstanceAttributeRequest | ActionModifyInstanceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attribute of the specified instance. You can specify only one attribute at a time.
        Note: Using this action to change the security groups associated with an elastic network interface (ENI)
        attached to an instance can result in an error if the instance has more than one ENI. To change the security
        groups associated with an ENI attached to an instance that has multiple ENIs, we recommend that you use the
        ModifyNetworkInterfaceAttribute action. To modify some attributes, the instance must be stopped. For more
        information, see Modify a stopped instance in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_instance_attribute(body, request_options=request_options))

    def reset_instance_attribute(
        self,
        body: ActionResetInstanceAttributeRequest | ActionResetInstanceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Resets an attribute of an instance to its default value. To reset the kernel or ramdisk, the instance must be
        in a stopped state. To reset the sourceDestCheck, the instance can be either running or stopped. The
        sourceDestCheck attribute controls whether source/destination checking is enabled. The default value is true,
        which means checking is enabled. This value must be false for a NAT instance to perform NAT. For more
        information, see NAT instances in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_instance_attribute(body, request_options=request_options))

    @property
    def with_raw_response(self) -> InstanceAttributeApiWithRawResponse:
        return self._with_raw_response


class AsyncInstanceAttributeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstanceAttributeApiWithRawResponse(client, server, auth)

    async def describe_instance_attribute(
        self,
        body: ActionDescribeInstanceAttributeRequest | ActionDescribeInstanceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified attribute of the specified instance. You can specify only one attribute at a time.
        Available attributes include SQL license exemption configuration for instances registered with the SQL LE
        service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_instance_attribute(body, request_options=request_options))

    async def modify_instance_attribute(
        self,
        body: ActionModifyInstanceAttributeRequest | ActionModifyInstanceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attribute of the specified instance. You can specify only one attribute at a time.
        Note: Using this action to change the security groups associated with an elastic network interface (ENI)
        attached to an instance can result in an error if the instance has more than one ENI. To change the security
        groups associated with an ENI attached to an instance that has multiple ENIs, we recommend that you use the
        ModifyNetworkInterfaceAttribute action. To modify some attributes, the instance must be stopped. For more
        information, see Modify a stopped instance in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_instance_attribute(body, request_options=request_options))

    async def reset_instance_attribute(
        self,
        body: ActionResetInstanceAttributeRequest | ActionResetInstanceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Resets an attribute of an instance to its default value. To reset the kernel or ramdisk, the instance must be
        in a stopped state. To reset the sourceDestCheck, the instance can be either running or stopped. The
        sourceDestCheck attribute controls whether source/destination checking is enabled. The default value is true,
        which means checking is enabled. This value must be false for a NAT instance to perform NAT. For more
        information, see NAT instances in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reset_instance_attribute(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInstanceAttributeApiWithRawResponse:
        return self._with_raw_response


class InstanceAttributeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_instance_attribute(
        self,
        body: ActionDescribeInstanceAttributeRequest | ActionDescribeInstanceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified attribute of the specified instance. You can specify only one attribute at a time.
        Available attributes include SQL license exemption configuration for instances registered with the SQL LE
        service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceAttributeRequest | ActionDescribeInstanceAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_instance_attribute(
        self,
        body: ActionModifyInstanceAttributeRequest | ActionModifyInstanceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified attribute of the specified instance. You can specify only one attribute at a time.
        Note: Using this action to change the security groups associated with an elastic network interface (ENI)
        attached to an instance can result in an error if the instance has more than one ENI. To change the security
        groups associated with an ENI attached to an instance that has multiple ENIs, we recommend that you use the
        ModifyNetworkInterfaceAttribute action. To modify some attributes, the instance must be stopped. For more
        information, see Modify a stopped instance in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyInstanceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyInstanceAttributeRequest | ActionModifyInstanceAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reset_instance_attribute(
        self,
        body: ActionResetInstanceAttributeRequest | ActionResetInstanceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets an attribute of an instance to its default value. To reset the kernel or ramdisk, the instance must be
        in a stopped state. To reset the sourceDestCheck, the instance can be either running or stopped. The
        sourceDestCheck attribute controls whether source/destination checking is enabled. The default value is true,
        which means checking is enabled. This value must be false for a NAT instance to perform NAT. For more
        information, see NAT instances in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetInstanceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetInstanceAttributeRequest | ActionResetInstanceAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncInstanceAttributeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_instance_attribute(
        self,
        body: ActionDescribeInstanceAttributeRequest | ActionDescribeInstanceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified attribute of the specified instance. You can specify only one attribute at a time.
        Available attributes include SQL license exemption configuration for instances registered with the SQL LE
        service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceAttributeRequest | ActionDescribeInstanceAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_instance_attribute(
        self,
        body: ActionModifyInstanceAttributeRequest | ActionModifyInstanceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified attribute of the specified instance. You can specify only one attribute at a time.
        Note: Using this action to change the security groups associated with an elastic network interface (ENI)
        attached to an instance can result in an error if the instance has more than one ENI. To change the security
        groups associated with an ENI attached to an instance that has multiple ENIs, we recommend that you use the
        ModifyNetworkInterfaceAttribute action. To modify some attributes, the instance must be stopped. For more
        information, see Modify a stopped instance in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyInstanceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyInstanceAttributeRequest | ActionModifyInstanceAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reset_instance_attribute(
        self,
        body: ActionResetInstanceAttributeRequest | ActionResetInstanceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets an attribute of an instance to its default value. To reset the kernel or ramdisk, the instance must be
        in a stopped state. To reset the sourceDestCheck, the instance can be either running or stopped. The
        sourceDestCheck attribute controls whether source/destination checking is enabled. The default value is true,
        which means checking is enabled. This value must be false for a NAT instance to perform NAT. For more
        information, see NAT instances in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetInstanceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetInstanceAttributeRequest | ActionResetInstanceAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
