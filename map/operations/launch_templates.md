<!-- Generated file — do not edit; regenerated with the SDK. -->

# LaunchTemplates — operations

Accessor: `client.launch_templates` · Source: `amazon_ec2/apis/launch_templates.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.launch_templates.create_launch_template

- **Route**: `POST /?Action=CreateLaunchTemplate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_launch_template(body: ActionCreateLaunchTemplateRequest | ActionCreateLaunchTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateLaunchTemplateRequest` | `amazon_ec2/models/action_create_launch_template_request.py` |
| `ActionCreateLaunchTemplateRequestDict` | `amazon_ec2/models/action_create_launch_template_request.py` |

### client.launch_templates.delete_launch_template

- **Route**: `POST /?Action=DeleteLaunchTemplate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_launch_template(body: ActionDeleteLaunchTemplateRequest | ActionDeleteLaunchTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteLaunchTemplateRequest` | `amazon_ec2/models/action_delete_launch_template_request.py` |
| `ActionDeleteLaunchTemplateRequestDict` | `amazon_ec2/models/action_delete_launch_template_request.py` |

### client.launch_templates.describe_launch_templates

- **Route**: `POST /?Action=DescribeLaunchTemplates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_launch_templates(body: ActionDescribeLaunchTemplatesRequest | ActionDescribeLaunchTemplatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeLaunchTemplatesRequest` | `amazon_ec2/models/action_describe_launch_templates_request.py` |
| `ActionDescribeLaunchTemplatesRequestDict` | `amazon_ec2/models/action_describe_launch_templates_request.py` |

### client.launch_templates.modify_launch_template

- **Route**: `POST /?Action=ModifyLaunchTemplate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_launch_template(body: ActionModifyLaunchTemplateRequest | ActionModifyLaunchTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyLaunchTemplateRequest` | `amazon_ec2/models/action_modify_launch_template_request.py` |
| `ActionModifyLaunchTemplateRequestDict` | `amazon_ec2/models/action_modify_launch_template_request.py` |

