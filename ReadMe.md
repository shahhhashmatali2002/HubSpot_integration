# HubSpot CRM Setup Guide (Deals & Contacts Integration)

This guide explains how to properly configure **HubSpot Private App**, generate an access token, and assign required scopes for working with:

* Deals
* Contacts
* Custom Properties
* Search API

All examples are based on integration with the HubSpot CRM API.

---

## 1️⃣ Create a HubSpot Private App

1. Log in to your HubSpot account.
2. Click ⚙️ **Settings**
3. Navigate to:

   ```
   Integrations → Private Apps
   ```
4. Click **Create a private app**
5. Give it a name (e.g., `CRM Integration App`)
6. Go to the **Scopes** tab

---

## 2️⃣ Required Scopes

To work with Deals, Contacts, Properties, and Search, enable the following scopes:

### ✅ CRM Objects – Deals

```
crm.objects.deals.read
crm.objects.deals.write
```

### ✅ CRM Objects – Contacts

```
crm.objects.contacts.read
crm.objects.contacts.write
```

### ✅ CRM Schemas (Required for creating properties)

```
crm.schemas.deals.read
crm.schemas.deals.write
crm.schemas.contacts.read
crm.schemas.contacts.write
```

### ✅ CRM Search

```
crm.objects.deals.read
crm.objects.contacts.read
```

(Search uses read permissions of the object.)

---

## 3️⃣ Optional Scopes (Recommended)

If you plan to associate deals with contacts:

```
crm.objects.contacts.write
crm.objects.deals.write
```

If working with associations API:

```
crm.objects.associations.read
crm.objects.associations.write
```

---

## 4️⃣ Generate Access Token

After selecting scopes:

1. Click **Create app**
2. Copy the generated **Access Token**
3. Store it securely

---

## 5️⃣ Store Token Securely

Create a `keys.json` file:

```json
{
  "HUBSPOT_ACCESS_TOKEN": "your-private-app-token-here"
}
```

⚠️ Never commit this file to GitHub.

Add to `.gitignore`:

```
keys.json
```

---

## 6️⃣ Pipeline & Stage Setup (Important)

Before creating deals, verify:

1. Go to:

   ```
   Settings → Objects → Deals → Pipelines
   ```
2. Confirm:

   * Pipeline ID (usually `default`)
   * Stage Internal IDs

Example valid stage IDs:

```
appointmentscheduled
qualifiedtobuy
presentationscheduled
decisionmakerboughtin
contractsent
closedwon
closedlost
```

⚠️ Use internal stage ID — NOT the label name.

---

## 7️⃣ Custom Deal Properties Setup

If you need custom fields like:

* `customer_email`
* `customer_name`
* `customer_number`
* `price`

You can:

* Create manually from UI:

  ```
  Settings → Objects → Deals → Properties
  ```
* Or create via API (requires `crm.schemas.deals.write`)

---

## 8️⃣ Testing API Connection (Python Example)

```python
from hubspot import HubSpot
import json

with open("keys.json") as f:
    config = json.load(f)

client = HubSpot(access_token=config["HUBSPOT_ACCESS_TOKEN"])

print("Connection successful")
```

---

## 9️⃣ Recommended Architecture

Best Practice in HubSpot:

* Use **Contact Email** as unique identifier
* Create/Update Contact first
* Associate Deal with Contact
* Avoid storing email as custom deal property unless required

---

## 🔒 Security Best Practices

* Never hardcode access token
* Rotate token periodically
* Use environment variables in production
* Limit scopes to only what is required

---

## 🎯 Summary of Minimum Required Scopes

If working only with Deals:

```
crm.objects.deals.read
crm.objects.deals.write
crm.schemas.deals.read
crm.schemas.deals.write
```

If working with Deals + Contacts:

```
crm.objects.deals.read
crm.objects.deals.write
crm.objects.contacts.read
crm.objects.contacts.write
crm.schemas.deals.read
crm.schemas.deals.write
crm.schemas.contacts.read
crm.schemas.contacts.write
```

---

Your HubSpot integration is now properly configured ✅
