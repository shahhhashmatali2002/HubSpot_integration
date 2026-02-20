from hubspot import HubSpot
from hubspot.crm.properties import PropertyCreate


client = HubSpot(access_token="xxxxxxxxx")

# def create_property(name, label, prop_type="string", field_type="text"):
#     property_input = PropertyCreate(
#         name=name,
#         label=label,
#         type=prop_type,
#         field_type=field_type,
#         group_name="dealinformation"  # REQUIRED for deals
#     )

#     return client.crm.properties.core_api.create(
#         object_type="deals",
#         property_create=property_input
#     )


# # Create properties
# create_property("customer_email", "Customer Email")
# create_property("customer_name", "Customer Name")
# create_property("customer_number", "Customer Number")
# create_property("price", "Price", prop_type="number", field_type="number")

# print("All properties created successfully")

# from hubspot.crm.objects import SimplePublicObjectInputForCreate

# deal = SimplePublicObjectInputForCreate(
#     properties={
#         "dealname": "Test Project",
#         "pipeline": "default",
#         "dealstage": "appointmentscheduled",
#         "customer_email": "test@example.com",
#         "customer_name": "Hashmat",
#         "customer_number": "1234567890",
#         "price": 5000
#     }
# )

# response = client.crm.objects.basic_api.create(
#     object_type="deals",
#     simple_public_object_input_for_create=deal
# )

# print("Created Deal ID:", response.id)

def upsert_deal(external_email, data):
    from hubspot.crm.objects import PublicObjectSearchRequest, SimplePublicObjectInput
    
    # Search existing deal
    search_request = PublicObjectSearchRequest(
        filter_groups=[{
            "filters": [{
                "propertyName": "customer_email",
                "operator": "EQ",
                "value": external_email
            }]
        }]
    )

    search_result = client.crm.objects.search_api.do_search(
        object_type="deals",
        public_object_search_request=search_request
    )

    if search_result.results:
        deal_id = search_result.results[0].id
        update_obj = SimplePublicObjectInput(properties=data)

        client.crm.objects.basic_api.update(
            object_type="deals",
            object_id=deal_id,
            simple_public_object_input=update_obj
        )

        print("Updated deal:", deal_id)
        return deal_id
    else:
        from hubspot.crm.objects import SimplePublicObjectInputForCreate

        create_obj = SimplePublicObjectInputForCreate(properties=data)

        response = client.crm.objects.basic_api.create(
            object_type="deals",
            simple_public_object_input_for_create=create_obj
        )

        print("Created deal:", response.id)
        return response.id


upsert_deal("test@example.com",{
        "dealname": "Test Project1",
        "pipeline": "default",
        "dealstage": "appointmentscheduled1",
        "customer_email": "test1@example.com",
        "customer_name": "Hashmat1",
        "customer_number": "12345678901",
        "price": 5000
    })