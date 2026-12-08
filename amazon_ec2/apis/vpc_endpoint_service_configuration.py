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
from ..models.action_create_vpc_endpoint_service_configuration_request import (
    ActionCreateVpcEndpointServiceConfigurationRequest,
    ActionCreateVpcEndpointServiceConfigurationRequestDict,
)
from ..models.action_delete_vpc_endpoint_service_configurations_request import (
    ActionDeleteVpcEndpointServiceConfigurationsRequest,
    ActionDeleteVpcEndpointServiceConfigurationsRequestDict,
)
from ..models.action_describe_vpc_endpoint_service_configurations_request import (
    ActionDescribeVpcEndpointServiceConfigurationsRequest,
    ActionDescribeVpcEndpointServiceConfigurationsRequestDict,
)
from ..models.action_modify_vpc_endpoint_service_configuration_request import (
    ActionModifyVpcEndpointServiceConfigurationRequest,
    ActionModifyVpcEndpointServiceConfigurationRequestDict,
)
from ..server.server import Server


class VpcEndpointServiceConfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcEndpointServiceConfigurationWithRawResponse(client, server, auth)

    def create_vpc_endpoint_service_configuration(
        self,
        body: (
            ActionCreateVpcEndpointServiceConfigurationRequest | ActionCreateVpcEndpointServiceConfigurationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPC endpoint service to which service consumers (Amazon Web Services accounts, users, and IAM
        roles) can connect. Before you create an endpoint service, you must create one of the following for your
        service: A Network Load Balancer. Service consumers connect to your service using an interface endpoint. A
        Gateway Load Balancer. Service consumers connect to your service using a Gateway Load Balancer endpoint. If you
        set the private DNS name, you must prove that you own the private DNS domain name. For more information, see the
        Amazon Web Services PrivateLink Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_vpc_endpoint_service_configuration(body, request_options=request_options)
        )

    def delete_vpc_endpoint_service_configurations(
        self,
        body: (
            ActionDeleteVpcEndpointServiceConfigurationsRequest
            | ActionDeleteVpcEndpointServiceConfigurationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC endpoint service configurations. Before you can delete an endpoint service
        configuration, you must reject any Available or PendingAcceptance interface endpoint connections that are
        attached to the service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_vpc_endpoint_service_configurations(body, request_options=request_options)
        )

    def describe_vpc_endpoint_service_configurations(
        self,
        body: (
            ActionDescribeVpcEndpointServiceConfigurationsRequest
            | ActionDescribeVpcEndpointServiceConfigurationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the VPC endpoint service configurations in your account (your services).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_vpc_endpoint_service_configurations(body, request_options=request_options)
        )

    def modify_vpc_endpoint_service_configuration(
        self,
        body: (
            ActionModifyVpcEndpointServiceConfigurationRequest | ActionModifyVpcEndpointServiceConfigurationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the attributes of the specified VPC endpoint service configuration. If you set or modify the private
        DNS name, you must prove that you own the private DNS domain name.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_vpc_endpoint_service_configuration(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> VpcEndpointServiceConfigurationWithRawResponse:
        return self._with_raw_response


class AsyncVpcEndpointServiceConfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcEndpointServiceConfigurationWithRawResponse(client, server, auth)

    async def create_vpc_endpoint_service_configuration(
        self,
        body: (
            ActionCreateVpcEndpointServiceConfigurationRequest | ActionCreateVpcEndpointServiceConfigurationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPC endpoint service to which service consumers (Amazon Web Services accounts, users, and IAM
        roles) can connect. Before you create an endpoint service, you must create one of the following for your
        service: A Network Load Balancer. Service consumers connect to your service using an interface endpoint. A
        Gateway Load Balancer. Service consumers connect to your service using a Gateway Load Balancer endpoint. If you
        set the private DNS name, you must prove that you own the private DNS domain name. For more information, see the
        Amazon Web Services PrivateLink Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_vpc_endpoint_service_configuration(
                body, request_options=request_options
            ),
        )

    async def delete_vpc_endpoint_service_configurations(
        self,
        body: (
            ActionDeleteVpcEndpointServiceConfigurationsRequest
            | ActionDeleteVpcEndpointServiceConfigurationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC endpoint service configurations. Before you can delete an endpoint service
        configuration, you must reject any Available or PendingAcceptance interface endpoint connections that are
        attached to the service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_vpc_endpoint_service_configurations(
                body, request_options=request_options
            ),
        )

    async def describe_vpc_endpoint_service_configurations(
        self,
        body: (
            ActionDescribeVpcEndpointServiceConfigurationsRequest
            | ActionDescribeVpcEndpointServiceConfigurationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the VPC endpoint service configurations in your account (your services).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_vpc_endpoint_service_configurations(
                body, request_options=request_options
            ),
        )

    async def modify_vpc_endpoint_service_configuration(
        self,
        body: (
            ActionModifyVpcEndpointServiceConfigurationRequest | ActionModifyVpcEndpointServiceConfigurationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the attributes of the specified VPC endpoint service configuration. If you set or modify the private
        DNS name, you must prove that you own the private DNS domain name.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_vpc_endpoint_service_configuration(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVpcEndpointServiceConfigurationWithRawResponse:
        return self._with_raw_response


class VpcEndpointServiceConfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc_endpoint_service_configuration(
        self,
        body: (
            ActionCreateVpcEndpointServiceConfigurationRequest | ActionCreateVpcEndpointServiceConfigurationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPC endpoint service to which service consumers (Amazon Web Services accounts, users, and IAM
        roles) can connect. Before you create an endpoint service, you must create one of the following for your
        service: A Network Load Balancer. Service consumers connect to your service using an interface endpoint. A
        Gateway Load Balancer. Service consumers connect to your service using a Gateway Load Balancer endpoint. If you
        set the private DNS name, you must prove that you own the private DNS domain name. For more information, see the
        Amazon Web Services PrivateLink Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcEndpointServiceConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateVpcEndpointServiceConfigurationRequest
                        | ActionCreateVpcEndpointServiceConfigurationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpc_endpoint_service_configurations(
        self,
        body: (
            ActionDeleteVpcEndpointServiceConfigurationsRequest
            | ActionDeleteVpcEndpointServiceConfigurationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC endpoint service configurations. Before you can delete an endpoint service
        configuration, you must reject any Available or PendingAcceptance interface endpoint connections that are
        attached to the service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcEndpointServiceConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteVpcEndpointServiceConfigurationsRequest
                        | ActionDeleteVpcEndpointServiceConfigurationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpc_endpoint_service_configurations(
        self,
        body: (
            ActionDescribeVpcEndpointServiceConfigurationsRequest
            | ActionDescribeVpcEndpointServiceConfigurationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the VPC endpoint service configurations in your account (your services).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEndpointServiceConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeVpcEndpointServiceConfigurationsRequest
                        | ActionDescribeVpcEndpointServiceConfigurationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_vpc_endpoint_service_configuration(
        self,
        body: (
            ActionModifyVpcEndpointServiceConfigurationRequest | ActionModifyVpcEndpointServiceConfigurationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the attributes of the specified VPC endpoint service configuration. If you set or modify the private
        DNS name, you must prove that you own the private DNS domain name.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcEndpointServiceConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyVpcEndpointServiceConfigurationRequest
                        | ActionModifyVpcEndpointServiceConfigurationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcEndpointServiceConfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpc_endpoint_service_configuration(
        self,
        body: (
            ActionCreateVpcEndpointServiceConfigurationRequest | ActionCreateVpcEndpointServiceConfigurationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPC endpoint service to which service consumers (Amazon Web Services accounts, users, and IAM
        roles) can connect. Before you create an endpoint service, you must create one of the following for your
        service: A Network Load Balancer. Service consumers connect to your service using an interface endpoint. A
        Gateway Load Balancer. Service consumers connect to your service using a Gateway Load Balancer endpoint. If you
        set the private DNS name, you must prove that you own the private DNS domain name. For more information, see the
        Amazon Web Services PrivateLink Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcEndpointServiceConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateVpcEndpointServiceConfigurationRequest
                        | ActionCreateVpcEndpointServiceConfigurationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpc_endpoint_service_configurations(
        self,
        body: (
            ActionDeleteVpcEndpointServiceConfigurationsRequest
            | ActionDeleteVpcEndpointServiceConfigurationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC endpoint service configurations. Before you can delete an endpoint service
        configuration, you must reject any Available or PendingAcceptance interface endpoint connections that are
        attached to the service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcEndpointServiceConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteVpcEndpointServiceConfigurationsRequest
                        | ActionDeleteVpcEndpointServiceConfigurationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpc_endpoint_service_configurations(
        self,
        body: (
            ActionDescribeVpcEndpointServiceConfigurationsRequest
            | ActionDescribeVpcEndpointServiceConfigurationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the VPC endpoint service configurations in your account (your services).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEndpointServiceConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeVpcEndpointServiceConfigurationsRequest
                        | ActionDescribeVpcEndpointServiceConfigurationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_vpc_endpoint_service_configuration(
        self,
        body: (
            ActionModifyVpcEndpointServiceConfigurationRequest | ActionModifyVpcEndpointServiceConfigurationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the attributes of the specified VPC endpoint service configuration. If you set or modify the private
        DNS name, you must prove that you own the private DNS domain name.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcEndpointServiceConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyVpcEndpointServiceConfigurationRequest
                        | ActionModifyVpcEndpointServiceConfigurationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
