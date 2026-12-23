# oden
The Oden Private Partner API exposes RESTful API endpoints for clients to get, create and update data on the Oden Platform.

The API is based on the OpenAPI 3.0 specification.
### Current Version
The URL, and host, for the current version is [https://api.oden.app/v2](https://api.oden.app/v2).

### Oden's Data Model
- **Organization**: This represents the Organization registered as an Oden customer. An organization has an associated collection of users, factories, lines, etc. This is the entity a specific authentication token is associated with.
- **Asset** or **Machinegroup**: Assets, or machinegroups, are collections of machines, which may either be a **Factory** or a **Line**:
  - **Factory**: Factories are collections of lines, representing a particular manufacturing location.
    - **Line**: Lines are collections of machines, often representing a particular production line. Lines may also have **Products** mapped to them, indicating what is currently being manufactured by the specific line.
      - **Machine**: Machines are the physical machines that make up a line
- **Product**: Products capture what entities a manufacturer produces
- **Interval**: An interval is a period of time that takes place on a manufacturing line and expresses some business concern. It's Oden's way of making metrics aggregatable, traceable, and relatable to a manufacturer.
  - **Run**: A run is a production interval that labels a period of production as being work on some single product
  - **Batch**: A batch is a production interval that represents a portion of a particular run
  - **State**: A state is an interval that tracks the availability or utilization of a line
    - **State Category**: A state category describes what state a line is in - such as ex. uptime, downtime, scrapping, etc.
    - **State Reason**: A state reason describes why a line is in a particular state - such as \"maintenance\" being a reason for the category \"downtime\".
  - **Custom**: A custom interval can track any other type of interval-based data a manufacturer might want to analyze. These are created on a per-factory basis.
- **Target**: Targets specify values and upper/lower thresholds for metrics when specific products are running on specific lines
- **Scrap/Yield**: Scrap/yield output specifies amount of produced product on a line during either a run or batch interval. Oden will categorize all output as either scrap or yield - as specified by the Scrap Yield Schema for a given factory. If you have other categories, like rework/blocked/off-grade, you must choose between categorizing those amounts as either good or bad production by specifying as scrap or yield. Clients may also add scrap codes (i.e., reasons) to a given Scrap Yield Data entry.
  - **Scrap Code**: A scrap code is a code that explains the reason for a scrap/yield raw data input - such as \"Rework\"
- **Quality Test**: Quality Tests are results of quality assurance tests done on site, and uploaded to Oden. They may be attached to a single Batch or Run.
- **Metric**: Known in factories as \"tags\", metrics are the raw data that is collected by Oden from the machines and devices on the factory floor.
- **Metric Group**: Metric groups are metrics that represent the same thing across different lines. They provide common display names for tags and allow labeling groups of tags as measuring key types of data like performance or production.
- **Maintenance Work Order**: A maintenance work order can be used to track work orders maintained in MaintainX and associate them with an Oden line. 

### Best Practices
Under the current implementation, the Oden API does not rate limit requests from clients.

However, rate limiting will be introduced in the near future and it is recommended that users design their API
clients to not exceed a request rate of **one per second**.

### Schema
All v2 API access is over HTTPS and accessed from https://api.oden.app/v2
All data is sent and received as JSON.

API requests with duplicate keys will process only the data for the first key detected and ignore the rest, so it's not recommended. Batching multiple messages in this way is currently not possible.
  - Example of duplicate key in JSON: {\"raw_data\":{\"scrap\":\"10\",\"scrap\":\"100\"}}

All timestamps are returned in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Times) format:

  `YYYY-MM-DDTHH:MM:SSZ`

All durations are returned in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Times) format with the largest unit of time being the hour:

   `PT[n]H[n]M[n]S`

All timestamps sent to the API in POST requests should be in ISO 8601 format.
### HTTP Verbs
The ONLY HTTP call type (sometimes called *verb* or *method*) used within Oden's API is **POST**.
There are three actions supported via a **POST**; call, search, set, and delete, together supporting CRUD operations;
  - **search** requests are used to search for and *read* objects in the Oden Platform
      - All Oden Objects may be uniquely identified by some combination of, or a single, parameter.
        - Ex a `line` my be identified by either:
          - `id`
          - `name` AND `factory`
  - **set** requests are used to *create* or *update* objects
  - **delete** requests are used to *delete* objects. If a delete endpoint is not yet implemented for a given object, users may choose to update the values of a specific entity to null or 0 values.

### URI Components
All endpoints may be accessed with the URI pattern:
`https://api.oden.app/v2/{object}/{action}`

Where:
  - `object` is the name of the object being requested:
       - `factory`, `quality_test`, `interval`, `line`, etc...
  - `action` is the name of the action being requested
    - `search` , `set` , `delete`

e.g. `https://api.oden.app/v2/factory/search`

# Authentication
Clients can authenticate through the v2 API using a Token provided by Oden. Tokens are opaque strings similar to
[Bearer](https://swagger.io/docs/specification/authentication/bearer-authentication/) tokens that the client must
pass in the [HTTP Authorization request header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Authorization) in every request.
The syntax is as follows:

`Authorization: <type> <credentials>`

Where \\<type\\> is \"Token\" and \\<credentials\\> is the Token string. For example:

`Authorization: Token tokenStringProvidedByOden`

Authenticating with an invalid Token will return `401 Unauthorized Error`.

Authenticating with a Token that is not authorized to read requested data will return `403 Forbidden Error`.

Some endpoints may require requests to be broken out by machinegroup (i.e., line or factory) and the number of
requests would scale accordingly. This multiplicity should be taken into consideration when deciding on the
frequency the API client makes requests to the Oden endpoints.

To authenticate in this [UI](https://api.oden.app/v2/ui/), click the Lock icon, and copy/paste the token into the Authorize box.


This Python package is automatically generated by the [OpenAPI Generator](https://openapi-generator.tech) project:

- API version: 2.0.0
- Package version: 1.0.0
- Generator version: 7.23.0
- Build package: org.openapitools.codegen.languages.PythonClientCodegen
For more information, please visit [https://oden.io/contact/](https://oden.io/contact/)

## Requirements.

Python 3.10+

## Installation & Usage
### pip install

If the python package is hosted on a repository, you can install directly using:

```sh
pip install git+https://github.com/odenio/oden-client-python3.git
```
(you may need to run `pip` with root permission: `sudo pip install git+https://github.com/odenio/oden-client-python3.git`)

Then import the package:
```python
import oden
```

### Setuptools

Install via [Setuptools](http://pypi.python.org/pypi/setuptools).

```sh
python setup.py install --user
```
(or `sudo python setup.py install` to install the package for all users)

Then import the package:
```python
import oden
```

### Tests

Execute `pytest` to run the tests.

## Getting Started

Please follow the [installation procedure](#installation--usage) and then run the following:

```python

import oden
from oden.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.oden.app
# See configuration.py for a list of all supported configuration parameters.
configuration = oden.Configuration(
    host = "https://api.oden.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyAuth
configuration.api_key['APIKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyAuth'] = 'Bearer'


# Enter a context with an instance of the API client
with oden.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = oden.ActionSchemasApi(api_client)
    search_unmapped_tags_request_devices_inner = {"id":"3b0a7f52-2c1d-4e8f-9a61-0c5d2e7b9f14"} # SearchUnmappedTagsRequestDevicesInner | 

    try:
        # Delete an action schema
        api_response = api_instance.delete_action_schema(search_unmapped_tags_request_devices_inner)
        print("The response of ActionSchemasApi->delete_action_schema:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling ActionSchemasApi->delete_action_schema: %s\n" % e)

```

## Documentation for API Endpoints

All URIs are relative to *https://api.oden.app*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*ActionSchemasApi* | [**delete_action_schema**](docs/ActionSchemasApi.md#delete_action_schema) | **POST** /v2/action_schema/delete | Delete an action schema
*ActionSchemasApi* | [**restore_action_schema_revision**](docs/ActionSchemasApi.md#restore_action_schema_revision) | **POST** /v2/action_schema_revision/restore | Restore an action schema to an earlier revision
*ActionSchemasApi* | [**search_action_schema_revisions**](docs/ActionSchemasApi.md#search_action_schema_revisions) | **POST** /v2/action_schema_revision/search | List an action schema&#39;s revisions
*ActionSchemasApi* | [**search_action_schemas**](docs/ActionSchemasApi.md#search_action_schemas) | **POST** /v2/action_schema/search | Search action schemas
*ActionSchemasApi* | [**set_action_schema**](docs/ActionSchemasApi.md#set_action_schema) | **POST** /v2/action_schema/set | Create or update an action schema
*AlertsApi* | [**disable_alert**](docs/AlertsApi.md#disable_alert) | **POST** /v2/alert/disable | Disable a threshold alert
*AlertsApi* | [**search_alerts**](docs/AlertsApi.md#search_alerts) | **POST** /v2/alert/search | Search threshold alerts
*AlertsApi* | [**set_alert**](docs/AlertsApi.md#set_alert) | **POST** /v2/alert/set | Create or update a threshold alert
*CalculatedMetricsApi* | [**delete_calculated_metric**](docs/CalculatedMetricsApi.md#delete_calculated_metric) | **POST** /v2/calculated_metric/delete | Delete a calculated metric
*CalculatedMetricsApi* | [**search_calculated_metrics**](docs/CalculatedMetricsApi.md#search_calculated_metrics) | **POST** /v2/calculated_metric/search | Search calculated metrics on a line
*CalculatedMetricsApi* | [**set_calculated_metric**](docs/CalculatedMetricsApi.md#set_calculated_metric) | **POST** /v2/calculated_metric/set | Create or update a calculated metric
*DashboardsApi* | [**archive_dashboard**](docs/DashboardsApi.md#archive_dashboard) | **POST** /v2/dashboard/archive | Archive a dashboard
*DashboardsApi* | [**clone_dashboard**](docs/DashboardsApi.md#clone_dashboard) | **POST** /v2/dashboard/clone | Clone a dashboard into your organization
*DashboardsApi* | [**create_dashboard**](docs/DashboardsApi.md#create_dashboard) | **POST** /v2/dashboard/create | Create an empty dashboard
*DashboardsApi* | [**create_dashboard_module**](docs/DashboardsApi.md#create_dashboard_module) | **POST** /v2/dashboard_module/create | Add an OQL module to a dashboard
*DashboardsApi* | [**delete_dashboard_module**](docs/DashboardsApi.md#delete_dashboard_module) | **POST** /v2/dashboard_module/delete | Delete an OQL dashboard module
*DashboardsApi* | [**execute_dashboard**](docs/DashboardsApi.md#execute_dashboard) | **POST** /v2/dashboard/execute | Execute a dashboard
*DashboardsApi* | [**get_dashboard**](docs/DashboardsApi.md#get_dashboard) | **POST** /v2/dashboard/get | Get a dashboard and its modules
*DashboardsApi* | [**search_dashboards**](docs/DashboardsApi.md#search_dashboards) | **POST** /v2/dashboard/search | List the dashboards you can see
*DashboardsApi* | [**update_dashboard**](docs/DashboardsApi.md#update_dashboard) | **POST** /v2/dashboard/update | Update a dashboard&#39;s settings
*DashboardsApi* | [**update_dashboard_module**](docs/DashboardsApi.md#update_dashboard_module) | **POST** /v2/dashboard_module/update | Update an OQL dashboard module
*IntervalsApi* | [**bulk_delete_intervals**](docs/IntervalsApi.md#bulk_delete_intervals) | **POST** /v2/intervals/delete | Delete intervals in a time range
*IntervalsApi* | [**bulk_set_intervals**](docs/IntervalsApi.md#bulk_set_intervals) | **POST** /v2/intervals/set | Create a set of intervals
*IntervalsApi* | [**bulk_update_intervals**](docs/IntervalsApi.md#bulk_update_intervals) | **POST** /v2/intervals/update | Update a set of intervals
*IntervalsApi* | [**delete_interval**](docs/IntervalsApi.md#delete_interval) | **POST** /v2/interval/delete | Delete an interval
*IntervalsApi* | [**delete_interval_type**](docs/IntervalsApi.md#delete_interval_type) | **POST** /v2/interval_type/delete | Delete a custom interval type
*IntervalsApi* | [**delete_metric_interval_type_mapping**](docs/IntervalsApi.md#delete_metric_interval_type_mapping) | **POST** /v2/metric_interval_type_mapping/delete | Unmap a metric from its custom interval type
*IntervalsApi* | [**search_interval_type_line_workflows**](docs/IntervalsApi.md#search_interval_type_line_workflows) | **POST** /v2/interval_type_line_workflows/search | Search per-line workflows of custom interval types
*IntervalsApi* | [**search_interval_types**](docs/IntervalsApi.md#search_interval_types) | **POST** /v2/interval_type/search | Search interval types
*IntervalsApi* | [**search_intervals**](docs/IntervalsApi.md#search_intervals) | **POST** /v2/interval/search | Search intervals on a line
*IntervalsApi* | [**search_metric_interval_type_mappings**](docs/IntervalsApi.md#search_metric_interval_type_mappings) | **POST** /v2/metric_interval_type_mapping/search | Search metric to custom interval type mappings
*IntervalsApi* | [**set_interval**](docs/IntervalsApi.md#set_interval) | **POST** /v2/interval/set | Create or update an interval
*IntervalsApi* | [**set_interval_type**](docs/IntervalsApi.md#set_interval_type) | **POST** /v2/interval_type/set | Create or update a custom interval type
*IntervalsApi* | [**set_interval_type_line_workflows**](docs/IntervalsApi.md#set_interval_type_line_workflows) | **POST** /v2/interval_type_line_workflows/set | Set per-line workflows of a custom interval type
*IntervalsApi* | [**set_metric_interval_type_mapping**](docs/IntervalsApi.md#set_metric_interval_type_mapping) | **POST** /v2/metric_interval_type_mapping/set | Map a metric to a custom interval type
*IntervalsApi* | [**update_interval**](docs/IntervalsApi.md#update_interval) | **POST** /v2/interval/update | Update an interval
*LineAttributesApi* | [**delete_attribute_type**](docs/LineAttributesApi.md#delete_attribute_type) | **POST** /v2/attribute_type/delete | Delete a line attribute type
*LineAttributesApi* | [**delete_line_attributes**](docs/LineAttributesApi.md#delete_line_attributes) | **POST** /v2/line_attributes/delete | Remove attribute values from a line
*LineAttributesApi* | [**search_attribute_types**](docs/LineAttributesApi.md#search_attribute_types) | **POST** /v2/attribute_type/search | Search line attribute types
*LineAttributesApi* | [**search_line_attributes**](docs/LineAttributesApi.md#search_line_attributes) | **POST** /v2/line_attributes/search | Get the attribute values set on lines
*LineAttributesApi* | [**search_lines_by_attribute**](docs/LineAttributesApi.md#search_lines_by_attribute) | **POST** /v2/line/search_by_attributes | Find lines by attribute value
*LineAttributesApi* | [**set_attribute_type**](docs/LineAttributesApi.md#set_attribute_type) | **POST** /v2/attribute_type/set | Create or update a line attribute type
*LineAttributesApi* | [**set_line_attributes**](docs/LineAttributesApi.md#set_line_attributes) | **POST** /v2/line_attributes/set | Set attribute values on a line
*MachineGroupsApi* | [**search_devices**](docs/MachineGroupsApi.md#search_devices) | **POST** /v2/device/search | Search devices
*MachineGroupsApi* | [**search_factories**](docs/MachineGroupsApi.md#search_factories) | **POST** /v2/factory/search | Search factories
*MachineGroupsApi* | [**search_lines**](docs/MachineGroupsApi.md#search_lines) | **POST** /v2/line/search | Search production lines
*MachineGroupsApi* | [**search_machines**](docs/MachineGroupsApi.md#search_machines) | **POST** /v2/machine/search | List the machines on a line
*MachineGroupsApi* | [**set_device**](docs/MachineGroupsApi.md#set_device) | **POST** /v2/device/set | Create or update a device
*MachineGroupsApi* | [**set_factory**](docs/MachineGroupsApi.md#set_factory) | **POST** /v2/factory/set | Create or update a factory
*MachineGroupsApi* | [**set_line**](docs/MachineGroupsApi.md#set_line) | **POST** /v2/line/set | Create or update a production line
*MachineGroupsApi* | [**set_machine**](docs/MachineGroupsApi.md#set_machine) | **POST** /v2/machine/set | Create or update a machine on a line
*MaintenanceWorkOrdersApi* | [**delete_maintenance_work_order**](docs/MaintenanceWorkOrdersApi.md#delete_maintenance_work_order) | **POST** /v2/maintenance_work_order/delete | Delete a maintenance work order
*MaintenanceWorkOrdersApi* | [**search_maintenance_work_orders**](docs/MaintenanceWorkOrdersApi.md#search_maintenance_work_orders) | **POST** /v2/maintenance_work_order/search | Search maintenance work orders
*MaintenanceWorkOrdersApi* | [**set_maintenance_work_order**](docs/MaintenanceWorkOrdersApi.md#set_maintenance_work_order) | **POST** /v2/maintenance_work_order/set | Create or update a maintenance work order
*MetricGroupsApi* | [**delete_metric_group**](docs/MetricGroupsApi.md#delete_metric_group) | **POST** /v2/metric_group/delete | Delete a metric group
*MetricGroupsApi* | [**delete_metric_group_mappings**](docs/MetricGroupsApi.md#delete_metric_group_mappings) | **POST** /v2/metric_group_mappings/delete | Unmap metrics from metric groups
*MetricGroupsApi* | [**search_metric_groups**](docs/MetricGroupsApi.md#search_metric_groups) | **POST** /v2/metric_group/search | Search metric groups
*MetricGroupsApi* | [**set_metric_group**](docs/MetricGroupsApi.md#set_metric_group) | **POST** /v2/metric_group/set | Create or update a metric group
*MetricGroupsApi* | [**set_metric_group_labels**](docs/MetricGroupsApi.md#set_metric_group_labels) | **POST** /v2/metric_group_labels/set | Replace a metric group&#39;s labels
*MetricGroupsApi* | [**set_metric_group_mappings**](docs/MetricGroupsApi.md#set_metric_group_mappings) | **POST** /v2/metric_group_mappings/set | Map metrics into metric groups
*MetricsApi* | [**delete_metrics**](docs/MetricsApi.md#delete_metrics) | **POST** /v2/metrics/delete | Delete raw metrics from a line
*MetricsApi* | [**search_metrics**](docs/MetricsApi.md#search_metrics) | **POST** /v2/metrics/search | Search metrics on a line
*MetricsApi* | [**search_unmapped_tags**](docs/MetricsApi.md#search_unmapped_tags) | **POST** /v2/unmapped_tag/search | Search the unmapped tags devices are streaming
*MetricsApi* | [**set_metrics**](docs/MetricsApi.md#set_metrics) | **POST** /v2/metrics/set | Create or update raw metrics on a line
*OQLApi* | [**delete_oql_macro**](docs/OQLApi.md#delete_oql_macro) | **POST** /v2/oql_macro/delete | Delete an OQL macro
*OQLApi* | [**restore_oql_macro_revision**](docs/OQLApi.md#restore_oql_macro_revision) | **POST** /v2/oql_macro_revision/restore | Restore an OQL macro to an earlier revision
*OQLApi* | [**run_oql_query**](docs/OQLApi.md#run_oql_query) | **POST** /v2/oql/query | Run an OQL query
*OQLApi* | [**search_oql_macro_revisions**](docs/OQLApi.md#search_oql_macro_revisions) | **POST** /v2/oql_macro_revision/search | List an OQL macro&#39;s revisions
*OQLApi* | [**search_oql_macros**](docs/OQLApi.md#search_oql_macros) | **POST** /v2/oql_macro/search | Search OQL macros
*OQLApi* | [**set_oql_macro**](docs/OQLApi.md#set_oql_macro) | **POST** /v2/oql_macro/set | Create or update an OQL macro
*PagesApi* | [**delete_page**](docs/PagesApi.md#delete_page) | **POST** /v2/page/delete | Delete a page
*PagesApi* | [**delete_page_component_template**](docs/PagesApi.md#delete_page_component_template) | **POST** /v2/page_component_template/delete | Delete a page component template
*PagesApi* | [**get_page**](docs/PagesApi.md#get_page) | **POST** /v2/page/get | Get a page&#39;s full configuration
*PagesApi* | [**publish_page**](docs/PagesApi.md#publish_page) | **POST** /v2/page/publish | Publish a page revision
*PagesApi* | [**restore_page_revision**](docs/PagesApi.md#restore_page_revision) | **POST** /v2/page_revision/restore | Restore an earlier page revision
*PagesApi* | [**search_page_component_templates**](docs/PagesApi.md#search_page_component_templates) | **POST** /v2/page_component_template/search | Search page component templates
*PagesApi* | [**search_page_revisions**](docs/PagesApi.md#search_page_revisions) | **POST** /v2/page_revision/search | List a page&#39;s revisions
*PagesApi* | [**search_page_templates**](docs/PagesApi.md#search_page_templates) | **POST** /v2/page_template/search | Search page templates
*PagesApi* | [**search_pages**](docs/PagesApi.md#search_pages) | **POST** /v2/page/search | Search Page Builder pages
*PagesApi* | [**set_page**](docs/PagesApi.md#set_page) | **POST** /v2/page/set | Create a page, or save a new revision of one
*PagesApi* | [**set_page_component_template**](docs/PagesApi.md#set_page_component_template) | **POST** /v2/page_component_template/set | Create or update a page component template
*ProcessAIApi* | [**get_process_ai_config**](docs/ProcessAIApi.md#get_process_ai_config) | **POST** /v2/process_ai_config/search | Get the Process AI config for a line
*ProcessAIApi* | [**search_process_ai_config_revisions**](docs/ProcessAIApi.md#search_process_ai_config_revisions) | **POST** /v2/process_ai_config_revisions/search | List revisions of a line&#39;s Process AI config
*ProcessAIApi* | [**set_process_ai_config**](docs/ProcessAIApi.md#set_process_ai_config) | **POST** /v2/process_ai_config/set | Save and publish a line&#39;s Process AI config
*ProductAttributesApi* | [**search_product_attributes**](docs/ProductAttributesApi.md#search_product_attributes) | **POST** /v2/product_attribute/search | Search product attributes
*ProductAttributesApi* | [**set_product_attribute**](docs/ProductAttributesApi.md#set_product_attribute) | **POST** /v2/product_attribute/set | Create or update a product attribute
*ProductMappingsApi* | [**delete_product_mapping**](docs/ProductMappingsApi.md#delete_product_mapping) | **POST** /v2/product_mapping/delete | Unmap a product from a line
*ProductMappingsApi* | [**search_product_mappings**](docs/ProductMappingsApi.md#search_product_mappings) | **POST** /v2/product_mapping/search | Search product-to-line mappings
*ProductMappingsApi* | [**set_product_mapping**](docs/ProductMappingsApi.md#set_product_mapping) | **POST** /v2/product_mapping/set | Map a product to a line
*ProductsApi* | [**delete_product**](docs/ProductsApi.md#delete_product) | **POST** /v2/product/delete | Delete a product
*ProductsApi* | [**search_products**](docs/ProductsApi.md#search_products) | **POST** /v2/product/search | Search products
*ProductsApi* | [**set_product**](docs/ProductsApi.md#set_product) | **POST** /v2/product/set | Create or update a product
*QualityTestApi* | [**bulk_delete_quality_tests**](docs/QualityTestApi.md#bulk_delete_quality_tests) | **POST** /v2/quality_tests/delete | Delete multiple quality tests
*QualityTestApi* | [**delete_quality_test**](docs/QualityTestApi.md#delete_quality_test) | **POST** /v2/quality_test/delete | Delete a quality test
*QualityTestApi* | [**search_quality_schemas**](docs/QualityTestApi.md#search_quality_schemas) | **POST** /v2/quality_schema/search | Search quality schemas for a factory
*QualityTestApi* | [**search_quality_tests**](docs/QualityTestApi.md#search_quality_tests) | **POST** /v2/quality_test/search | Search quality tests
*QualityTestApi* | [**set_quality_schema**](docs/QualityTestApi.md#set_quality_schema) | **POST** /v2/quality_schema/set | Create or update an offline quality schema
*QualityTestApi* | [**set_quality_test**](docs/QualityTestApi.md#set_quality_test) | **POST** /v2/quality_test/set | Create or update a quality test result
*ScrapYieldDataApi* | [**delete_scrap_yield**](docs/ScrapYieldDataApi.md#delete_scrap_yield) | **POST** /v2/scrap_yield/delete | Delete a scrap/yield record
*ScrapYieldDataApi* | [**delete_scrap_yield_schema**](docs/ScrapYieldDataApi.md#delete_scrap_yield_schema) | **POST** /v2/scrap_yield_schema/delete | Delete a factory&#39;s scrap/yield schema
*ScrapYieldDataApi* | [**search_scrap_codes**](docs/ScrapYieldDataApi.md#search_scrap_codes) | **POST** /v2/scrap_code/search | Search a factory&#39;s scrap codes
*ScrapYieldDataApi* | [**search_scrap_yield**](docs/ScrapYieldDataApi.md#search_scrap_yield) | **POST** /v2/scrap_yield/search | Search scrap/yield records
*ScrapYieldDataApi* | [**search_scrap_yield_schemas**](docs/ScrapYieldDataApi.md#search_scrap_yield_schemas) | **POST** /v2/scrap_yield_schema/search | Get a factory&#39;s scrap/yield schema
*ScrapYieldDataApi* | [**set_scrap_codes**](docs/ScrapYieldDataApi.md#set_scrap_codes) | **POST** /v2/scrap_codes/set | Create scrap codes for a factory
*ScrapYieldDataApi* | [**set_scrap_yield**](docs/ScrapYieldDataApi.md#set_scrap_yield) | **POST** /v2/scrap_yield/set | Create or update a scrap/yield record
*ScrapYieldDataApi* | [**set_scrap_yield_schema**](docs/ScrapYieldDataApi.md#set_scrap_yield_schema) | **POST** /v2/scrap_yield_schema/set | Create or update a factory&#39;s scrap/yield schema
*ShiftsApi* | [**delete_shift_group**](docs/ShiftsApi.md#delete_shift_group) | **POST** /v2/shift_group/delete | Delete a shift group and its shifts
*ShiftsApi* | [**search_shift_groups**](docs/ShiftsApi.md#search_shift_groups) | **POST** /v2/shift_group/search | Search shift groups by id, line, or factory
*ShiftsApi* | [**set_shift_group**](docs/ShiftsApi.md#set_shift_group) | **POST** /v2/shift_group/set | Create or update a shift group, its lines, and its shifts
*StatesApi* | [**delete_state_category**](docs/StatesApi.md#delete_state_category) | **POST** /v2/state_category/delete | Delete a state category
*StatesApi* | [**delete_state_reasons**](docs/StatesApi.md#delete_state_reasons) | **POST** /v2/state_reason/delete | Remove a state reason from one or more lines
*StatesApi* | [**search_state_categories**](docs/StatesApi.md#search_state_categories) | **POST** /v2/state_category/search | Search state categories
*StatesApi* | [**search_state_reasons**](docs/StatesApi.md#search_state_reasons) | **POST** /v2/state_reason/search | Search state reasons on one or more lines
*StatesApi* | [**set_state_category**](docs/StatesApi.md#set_state_category) | **POST** /v2/state_category/set | Create or update a state category
*StatesApi* | [**set_state_reasons**](docs/StatesApi.md#set_state_reasons) | **POST** /v2/state_reason/set | Create a state reason on one or more lines
*StatesApi* | [**update_state_reasons**](docs/StatesApi.md#update_state_reasons) | **POST** /v2/state_reason/update | Rename, activate or deactivate a state reason on one or more lines
*TargetsApi* | [**bulk_set_targets**](docs/TargetsApi.md#bulk_set_targets) | **POST** /v2/targets/set | Create or update many metric targets at once
*TargetsApi* | [**delete_target**](docs/TargetsApi.md#delete_target) | **POST** /v2/target/delete | Delete a metric target
*TargetsApi* | [**search_targets**](docs/TargetsApi.md#search_targets) | **POST** /v2/target/search | Search metric targets
*TargetsApi* | [**set_performance_target**](docs/TargetsApi.md#set_performance_target) | **POST** /v2/performance_target/set | Create or update a line&#39;s performance (rate) target for a product
*TargetsApi* | [**set_target**](docs/TargetsApi.md#set_target) | **POST** /v2/target/set | Create or update a metric target
*TurbineApi* | [**delete_oql_generated_metric**](docs/TurbineApi.md#delete_oql_generated_metric) | **POST** /v2/oql_generated_metric/delete | Delete an OQL-generated metric
*TurbineApi* | [**delete_scheduled_query**](docs/TurbineApi.md#delete_scheduled_query) | **POST** /v2/scheduled_query/delete | Delete a scheduled OQL query
*TurbineApi* | [**search_oql_generated_metrics**](docs/TurbineApi.md#search_oql_generated_metrics) | **POST** /v2/oql_generated_metric/search | Search OQL-generated metrics
*TurbineApi* | [**search_scheduled_queries**](docs/TurbineApi.md#search_scheduled_queries) | **POST** /v2/scheduled_query/search | Search scheduled OQL queries
*TurbineApi* | [**search_scheduled_query_tasks**](docs/TurbineApi.md#search_scheduled_query_tasks) | **POST** /v2/scheduled_query_task/search | Search scheduled query executions
*TurbineApi* | [**set_oql_generated_metric**](docs/TurbineApi.md#set_oql_generated_metric) | **POST** /v2/oql_generated_metric/set | Create or update an OQL-generated metric
*TurbineApi* | [**set_scheduled_query**](docs/TurbineApi.md#set_scheduled_query) | **POST** /v2/scheduled_query/set | Create or update a scheduled OQL query
*UsersApi* | [**create_factory_user**](docs/UsersApi.md#create_factory_user) | **POST** /v2/factory_user/create | Create an operator or monitor login for a factory
*UsersApi* | [**create_user**](docs/UsersApi.md#create_user) | **POST** /v2/user/create | Create a user and email them an invite
*UsersApi* | [**delete_user**](docs/UsersApi.md#delete_user) | **POST** /v2/user/delete | Delete a user
*UsersApi* | [**resend_user_invite**](docs/UsersApi.md#resend_user_invite) | **POST** /v2/user_invite/resend | Email a user a new invite
*UsersApi* | [**search_users**](docs/UsersApi.md#search_users) | **POST** /v2/user/search | Search the users of your organization
*UsersApi* | [**update_factory_user**](docs/UsersApi.md#update_factory_user) | **POST** /v2/factory_user/update | Change the username, password or factory of an operator or monitor login
*UsersApi* | [**update_user**](docs/UsersApi.md#update_user) | **POST** /v2/user/update | Grant or remove a user&#39;s organization admin status
*WindowedMetricsApi* | [**delete_windowed_metric**](docs/WindowedMetricsApi.md#delete_windowed_metric) | **POST** /v2/windowed_metric/delete | Delete a windowed metric
*WindowedMetricsApi* | [**search_windowed_metric_template_functions**](docs/WindowedMetricsApi.md#search_windowed_metric_template_functions) | **POST** /v2/windowed_metric_template_function/search | List windowed metric template functions
*WindowedMetricsApi* | [**search_windowed_metrics**](docs/WindowedMetricsApi.md#search_windowed_metrics) | **POST** /v2/windowed_metric/search | Search windowed metrics on a line


## Documentation For Models

 - [ActionSchema](docs/ActionSchema.md)
 - [ActionSchemaRevision](docs/ActionSchemaRevision.md)
 - [Alert](docs/Alert.md)
 - [AlertBound](docs/AlertBound.md)
 - [AlertKind](docs/AlertKind.md)
 - [AlertSubscription](docs/AlertSubscription.md)
 - [AttributeType](docs/AttributeType.md)
 - [BatchMetadata](docs/BatchMetadata.md)
 - [BulkDeleteIntervals200Response](docs/BulkDeleteIntervals200Response.md)
 - [BulkDeleteQualityTestsRequest](docs/BulkDeleteQualityTestsRequest.md)
 - [BulkSetTargetsRequest](docs/BulkSetTargetsRequest.md)
 - [BulkUpdateIntervals200Response](docs/BulkUpdateIntervals200Response.md)
 - [BulkUpdateIntervals200ResponseFailedIntervalsInner](docs/BulkUpdateIntervals200ResponseFailedIntervalsInner.md)
 - [CalculatedMetric](docs/CalculatedMetric.md)
 - [CloneDashboardRequest](docs/CloneDashboardRequest.md)
 - [CreateDashboardModuleRequest](docs/CreateDashboardModuleRequest.md)
 - [CreateDashboardRequest](docs/CreateDashboardRequest.md)
 - [CreateFactoryUserRequest](docs/CreateFactoryUserRequest.md)
 - [CreateUserRequest](docs/CreateUserRequest.md)
 - [CustomMetadata](docs/CustomMetadata.md)
 - [Dashboard](docs/Dashboard.md)
 - [DashboardColumnSpec](docs/DashboardColumnSpec.md)
 - [DashboardExecuteFilters](docs/DashboardExecuteFilters.md)
 - [DashboardExecuteFiltersCustomIntervalsInner](docs/DashboardExecuteFiltersCustomIntervalsInner.md)
 - [DashboardExecuteFiltersLinesInner](docs/DashboardExecuteFiltersLinesInner.md)
 - [DashboardExecuteFiltersStates](docs/DashboardExecuteFiltersStates.md)
 - [DashboardExecuteFiltersStatesStateCategoryAndReasonsInner](docs/DashboardExecuteFiltersStatesStateCategoryAndReasonsInner.md)
 - [DashboardExecuteRange](docs/DashboardExecuteRange.md)
 - [DashboardExecuteRequest](docs/DashboardExecuteRequest.md)
 - [DashboardExecuteResult](docs/DashboardExecuteResult.md)
 - [DashboardExecuteResultRange](docs/DashboardExecuteResultRange.md)
 - [DashboardModule](docs/DashboardModule.md)
 - [DashboardUsergroupsInner](docs/DashboardUsergroupsInner.md)
 - [DashboardVariable](docs/DashboardVariable.md)
 - [DeleteCalculatedMetricRequest](docs/DeleteCalculatedMetricRequest.md)
 - [DeleteLineAttributesRequest](docs/DeleteLineAttributesRequest.md)
 - [DeleteMetricGroupRequest](docs/DeleteMetricGroupRequest.md)
 - [DeleteMetricIntervalTypeMappingRequest](docs/DeleteMetricIntervalTypeMappingRequest.md)
 - [DeleteMetricsRequest](docs/DeleteMetricsRequest.md)
 - [DeleteShiftGroup200Response](docs/DeleteShiftGroup200Response.md)
 - [DeleteShiftGroupRequest](docs/DeleteShiftGroupRequest.md)
 - [DeleteStateReasonsRequest](docs/DeleteStateReasonsRequest.md)
 - [DeleteUser200Response](docs/DeleteUser200Response.md)
 - [Device](docs/Device.md)
 - [DeviceTags](docs/DeviceTags.md)
 - [DeviceTagsDevice](docs/DeviceTagsDevice.md)
 - [Factory](docs/Factory.md)
 - [GenericError](docs/GenericError.md)
 - [GetDashboardRequest](docs/GetDashboardRequest.md)
 - [GetPageRequest](docs/GetPageRequest.md)
 - [GetProcessAiConfigRequest](docs/GetProcessAiConfigRequest.md)
 - [Interval](docs/Interval.md)
 - [IntervalBulkCreate](docs/IntervalBulkCreate.md)
 - [IntervalBulkDelete](docs/IntervalBulkDelete.md)
 - [IntervalBulkUpdate](docs/IntervalBulkUpdate.md)
 - [IntervalMetadata](docs/IntervalMetadata.md)
 - [IntervalType](docs/IntervalType.md)
 - [IntervalTypeLineWorkflow](docs/IntervalTypeLineWorkflow.md)
 - [IntervalTypeSet](docs/IntervalTypeSet.md)
 - [IntervalTypeWorkflowType](docs/IntervalTypeWorkflowType.md)
 - [Line](docs/Line.md)
 - [LineAttribute](docs/LineAttribute.md)
 - [Machine](docs/Machine.md)
 - [MaintenanceWorkOrder](docs/MaintenanceWorkOrder.md)
 - [Match](docs/Match.md)
 - [Metric](docs/Metric.md)
 - [MetricGroup](docs/MetricGroup.md)
 - [MetricGroupLabel](docs/MetricGroupLabel.md)
 - [MetricGroupMapping](docs/MetricGroupMapping.md)
 - [MetricIntervalTypeMapping](docs/MetricIntervalTypeMapping.md)
 - [MetricType](docs/MetricType.md)
 - [OQLGeneratedMetric](docs/OQLGeneratedMetric.md)
 - [OQLMacro](docs/OQLMacro.md)
 - [OQLMacroRevision](docs/OQLMacroRevision.md)
 - [OQLQuery](docs/OQLQuery.md)
 - [Page](docs/Page.md)
 - [PageComponent](docs/PageComponent.md)
 - [PageComponentTemplate](docs/PageComponentTemplate.md)
 - [PageRevision](docs/PageRevision.md)
 - [PageRevisionStatus](docs/PageRevisionStatus.md)
 - [PageTemplate](docs/PageTemplate.md)
 - [ParameterError](docs/ParameterError.md)
 - [ProcessAIConfig](docs/ProcessAIConfig.md)
 - [Product](docs/Product.md)
 - [ProductAttribute](docs/ProductAttribute.md)
 - [ProductMapping](docs/ProductMapping.md)
 - [PublishPageRequest](docs/PublishPageRequest.md)
 - [QualitySchema](docs/QualitySchema.md)
 - [QualityTest](docs/QualityTest.md)
 - [RestoreActionSchemaRevisionRequest](docs/RestoreActionSchemaRevisionRequest.md)
 - [RestoreOqlMacroRevisionRequest](docs/RestoreOqlMacroRevisionRequest.md)
 - [RestorePageRevisionRequest](docs/RestorePageRevisionRequest.md)
 - [RunMetadata](docs/RunMetadata.md)
 - [ScheduledQuery](docs/ScheduledQuery.md)
 - [ScheduledQueryTask](docs/ScheduledQueryTask.md)
 - [ScheduledQueryTaskStatus](docs/ScheduledQueryTaskStatus.md)
 - [ScrapCode](docs/ScrapCode.md)
 - [ScrapYieldData](docs/ScrapYieldData.md)
 - [ScrapYieldSchema](docs/ScrapYieldSchema.md)
 - [SearchAlertsRequest](docs/SearchAlertsRequest.md)
 - [SearchCalculatedMetricsRequest](docs/SearchCalculatedMetricsRequest.md)
 - [SearchDashboardsRequest](docs/SearchDashboardsRequest.md)
 - [SearchDevicesRequest](docs/SearchDevicesRequest.md)
 - [SearchIntervalTypeLineWorkflowsRequest](docs/SearchIntervalTypeLineWorkflowsRequest.md)
 - [SearchLineAttributes200ResponseInner](docs/SearchLineAttributes200ResponseInner.md)
 - [SearchLineAttributesRequest](docs/SearchLineAttributesRequest.md)
 - [SearchLines400Response](docs/SearchLines400Response.md)
 - [SearchLines409Response](docs/SearchLines409Response.md)
 - [SearchLines500Response](docs/SearchLines500Response.md)
 - [SearchLinesByAttributeRequest](docs/SearchLinesByAttributeRequest.md)
 - [SearchLinesByAttributeRequestConditionsInner](docs/SearchLinesByAttributeRequestConditionsInner.md)
 - [SearchMachinesRequest](docs/SearchMachinesRequest.md)
 - [SearchMaintenanceWorkOrdersRequest](docs/SearchMaintenanceWorkOrdersRequest.md)
 - [SearchMetricIntervalTypeMappingsRequest](docs/SearchMetricIntervalTypeMappingsRequest.md)
 - [SearchMetricsRequest](docs/SearchMetricsRequest.md)
 - [SearchOqlGeneratedMetricsRequest](docs/SearchOqlGeneratedMetricsRequest.md)
 - [SearchOqlMacroRevisionsRequest](docs/SearchOqlMacroRevisionsRequest.md)
 - [SearchOqlMacrosRequest](docs/SearchOqlMacrosRequest.md)
 - [SearchPageRevisionsRequest](docs/SearchPageRevisionsRequest.md)
 - [SearchPagesRequest](docs/SearchPagesRequest.md)
 - [SearchProcessAiConfigRevisionsRequest](docs/SearchProcessAiConfigRevisionsRequest.md)
 - [SearchScheduledQueriesRequest](docs/SearchScheduledQueriesRequest.md)
 - [SearchScheduledQueryTasksRequest](docs/SearchScheduledQueryTasksRequest.md)
 - [SearchScrapCodesRequest](docs/SearchScrapCodesRequest.md)
 - [SearchScrapYieldRequest](docs/SearchScrapYieldRequest.md)
 - [SearchShiftGroupsRequest](docs/SearchShiftGroupsRequest.md)
 - [SearchUnmappedTagsRequest](docs/SearchUnmappedTagsRequest.md)
 - [SearchUnmappedTagsRequestDevicesInner](docs/SearchUnmappedTagsRequestDevicesInner.md)
 - [SearchUsersRequest](docs/SearchUsersRequest.md)
 - [SearchWindowedMetricTemplateFunctionsRequest](docs/SearchWindowedMetricTemplateFunctionsRequest.md)
 - [SetActionSchemaRequest](docs/SetActionSchemaRequest.md)
 - [SetAlertRequest](docs/SetAlertRequest.md)
 - [SetAlertRequestSubscriptions](docs/SetAlertRequestSubscriptions.md)
 - [SetCalculatedMetricRequest](docs/SetCalculatedMetricRequest.md)
 - [SetCalculatedMetricRequestComponentsInner](docs/SetCalculatedMetricRequestComponentsInner.md)
 - [SetCalculatedMetricRequestMachine](docs/SetCalculatedMetricRequestMachine.md)
 - [SetDeviceRequest](docs/SetDeviceRequest.md)
 - [SetFactoryRequest](docs/SetFactoryRequest.md)
 - [SetIntervalTypeLineWorkflowsRequest](docs/SetIntervalTypeLineWorkflowsRequest.md)
 - [SetIntervalTypeLineWorkflowsRequestWorkflowsInner](docs/SetIntervalTypeLineWorkflowsRequestWorkflowsInner.md)
 - [SetLineAttributesRequest](docs/SetLineAttributesRequest.md)
 - [SetLineRequest](docs/SetLineRequest.md)
 - [SetMachineRequest](docs/SetMachineRequest.md)
 - [SetMetricGroupLabelsRequest](docs/SetMetricGroupLabelsRequest.md)
 - [SetMetricGroupMappingsRequest](docs/SetMetricGroupMappingsRequest.md)
 - [SetMetricGroupRequest](docs/SetMetricGroupRequest.md)
 - [SetMetricIntervalTypeMappingRequest](docs/SetMetricIntervalTypeMappingRequest.md)
 - [SetMetricsRequest](docs/SetMetricsRequest.md)
 - [SetMetricsRequestMetricsInner](docs/SetMetricsRequestMetricsInner.md)
 - [SetOqlMacroRequest](docs/SetOqlMacroRequest.md)
 - [SetPageRequest](docs/SetPageRequest.md)
 - [SetPageRequestComponentsInner](docs/SetPageRequestComponentsInner.md)
 - [SetPageRequestLabelsInner](docs/SetPageRequestLabelsInner.md)
 - [SetPerformanceTargetRequest](docs/SetPerformanceTargetRequest.md)
 - [SetProcessAiConfigRequest](docs/SetProcessAiConfigRequest.md)
 - [SetScrapCodesRequest](docs/SetScrapCodesRequest.md)
 - [SetScrapCodesRequestScrapCodesInner](docs/SetScrapCodesRequestScrapCodesInner.md)
 - [SetScrapYieldRequest](docs/SetScrapYieldRequest.md)
 - [Shift](docs/Shift.md)
 - [ShiftGroup](docs/ShiftGroup.md)
 - [StateCategory](docs/StateCategory.md)
 - [StateCategoryDetail](docs/StateCategoryDetail.md)
 - [StateCategorySearch](docs/StateCategorySearch.md)
 - [StateCategorySet](docs/StateCategorySet.md)
 - [StateCategoryType](docs/StateCategoryType.md)
 - [StateMetadata](docs/StateMetadata.md)
 - [StateReason](docs/StateReason.md)
 - [StateReasonDetail](docs/StateReasonDetail.md)
 - [StateReasonSearch](docs/StateReasonSearch.md)
 - [StateReasonSet](docs/StateReasonSet.md)
 - [Target](docs/Target.md)
 - [Unit](docs/Unit.md)
 - [UpdateDashboardModuleRequest](docs/UpdateDashboardModuleRequest.md)
 - [UpdateDashboardRequest](docs/UpdateDashboardRequest.md)
 - [UpdateFactoryUserRequest](docs/UpdateFactoryUserRequest.md)
 - [UpdateStateReasonsRequest](docs/UpdateStateReasonsRequest.md)
 - [UpdateUserRequest](docs/UpdateUserRequest.md)
 - [User](docs/User.md)
 - [UserTeam](docs/UserTeam.md)
 - [UserType](docs/UserType.md)
 - [WindowedMetric](docs/WindowedMetric.md)
 - [WindowedMetricSourceMetricsInner](docs/WindowedMetricSourceMetricsInner.md)
 - [WindowedMetricTemplateFunction](docs/WindowedMetricTemplateFunction.md)
 - [WorkflowMode](docs/WorkflowMode.md)


<a id="documentation-for-authorization"></a>
## Documentation For Authorization


Authentication schemes defined for the API:
<a id="APIKeyAuth"></a>
### APIKeyAuth

- **Type**: API key
- **API key parameter name**: Authorization
- **Location**: HTTP header


## Author

support@oden.io


