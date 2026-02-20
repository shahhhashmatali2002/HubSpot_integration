import json
from hubspot import HubSpot
from hubspot.crm.properties import PropertyCreate
from hubspot.crm.objects import (
    SimplePublicObjectInputForCreate,
    SimplePublicObjectInput,
    PublicObjectSearchRequest
)


class HubSpotClient:
    def __init__(self, config_path="keys.json"):
        self.access_token = self._load_token(config_path)
        self.client = HubSpot(access_token=self.access_token)

    def _load_token(self, path):
        with open(path, "r") as f:
            config = json.load(f)
        return config["HUBSPOT_ACCESS_TOKEN"]

    # ----------------------------
    # PROPERTY METHODS
    # ----------------------------
    def create_property(self, name, label, prop_type="string", field_type="text"):
        property_input = PropertyCreate(
            name=name,
            label=label,
            type=prop_type,
            field_type=field_type,
            group_name="dealinformation"
        )

        return self.client.crm.properties.core_api.create(
            object_type="deals",
            property_create=property_input
        )

    def create_default_properties(self):
        self.create_property("customer_email", "Customer Email")
        self.create_property("customer_name", "Customer Name")
        self.create_property("customer_number", "Customer Number")
        self.create_property("price", "Price", prop_type="number", field_type="number")
        print("✅ Properties created successfully")

    # ----------------------------
    # DEAL METHODS
    # ----------------------------
    def create_deal(self, deal_data):
        deal = SimplePublicObjectInputForCreate(properties=deal_data)

        response = self.client.crm.objects.basic_api.create(
            object_type="deals",
            simple_public_object_input_for_create=deal
        )

        print("✅ Created Deal ID:", response.id)
        return response.id

    def update_deal(self, deal_id, deal_data):
        update_obj = SimplePublicObjectInput(properties=deal_data)

        response = self.client.crm.objects.basic_api.update(
            object_type="deals",
            object_id=deal_id,
            simple_public_object_input=update_obj
        )

        print("✅ Updated Deal ID:", response.id)
        return response.id

    def upsert_deal(self, external_email, deal_data):
        search_request = PublicObjectSearchRequest(
            limit=1,
            filter_groups=[{
                "filters": [{
                    "propertyName": "customer_email",
                    "operator": "EQ",
                    "value": external_email
                }]
            }]
        )

        search_result = self.client.crm.objects.search_api.do_search(
            object_type="deals",
            public_object_search_request=search_request
        )

        if search_result.results:
            deal_id = search_result.results[0].id
            return self.update_deal(deal_id, deal_data)
        else:
            return self.create_deal(deal_data)


# ---------------------------------
# MAIN EXECUTION
# ---------------------------------

if __name__ == "__main__":
    hubspot_service = HubSpotClient()

    # Optional: create properties once
    # hubspot_service.create_default_properties()

    email = "test@example.com"

    deal_payload = {
        "dealname": "Test Project OOP",
        "pipeline": "default",
        "dealstage": "appointmentscheduled",
        "customer_email": email,
        "customer_name": "Hashmat",
        "customer_number": "1234567890",
        "price": 5000
    }

    hubspot_service.upsert_deal(email, deal_payload)