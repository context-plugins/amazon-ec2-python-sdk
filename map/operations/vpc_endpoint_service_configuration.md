<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcEndpointServiceConfiguration — operations

Accessor: `client.vpc_endpoint_service_configuration` · Source: `amazon_ec2/apis/vpc_endpoint_service_configuration.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_endpoint_service_configuration.create_vpc_endpoint_service_configuration

- **Route**: `POST /?Action=CreateVpcEndpointServiceConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_endpoint_service_configuration(body: ActionCreateVpcEndpointServiceConfigurationRequest | ActionCreateVpcEndpointServiceConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpcEndpointServiceConfigurationRequest` | `amazon_ec2/models/action_create_vpc_endpoint_service_configuration_request.py` |
| `ActionCreateVpcEndpointServiceConfigurationRequestDict` | `amazon_ec2/models/action_create_vpc_endpoint_service_configuration_request.py` |

### client.vpc_endpoint_service_configuration.delete_vpc_endpoint_service_configurations

- **Route**: `POST /?Action=DeleteVpcEndpointServiceConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_endpoint_service_configurations(body: ActionDeleteVpcEndpointServiceConfigurationsRequest | ActionDeleteVpcEndpointServiceConfigurationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpcEndpointServiceConfigurationsRequest` | `amazon_ec2/models/action_delete_vpc_endpoint_service_configurations_request.py` |
| `ActionDeleteVpcEndpointServiceConfigurationsRequestDict` | `amazon_ec2/models/action_delete_vpc_endpoint_service_configurations_request.py` |

### client.vpc_endpoint_service_configuration.describe_vpc_endpoint_service_configurations

- **Route**: `POST /?Action=DescribeVpcEndpointServiceConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_endpoint_service_configurations(body: ActionDescribeVpcEndpointServiceConfigurationsRequest | ActionDescribeVpcEndpointServiceConfigurationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcEndpointServiceConfigurationsRequest` | `amazon_ec2/models/action_describe_vpc_endpoint_service_configurations_request.py` |
| `ActionDescribeVpcEndpointServiceConfigurationsRequestDict` | `amazon_ec2/models/action_describe_vpc_endpoint_service_configurations_request.py` |

### client.vpc_endpoint_service_configuration.modify_vpc_endpoint_service_configuration

- **Route**: `POST /?Action=ModifyVpcEndpointServiceConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_endpoint_service_configuration(body: ActionModifyVpcEndpointServiceConfigurationRequest | ActionModifyVpcEndpointServiceConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcEndpointServiceConfigurationRequest` | `amazon_ec2/models/action_modify_vpc_endpoint_service_configuration_request.py` |
| `ActionModifyVpcEndpointServiceConfigurationRequestDict` | `amazon_ec2/models/action_modify_vpc_endpoint_service_configuration_request.py` |

