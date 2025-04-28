import hashlib
import requests
from mailchimp_marketing import Client
from mailchimp_marketing.api_client import ApiClientError
from django.conf import settings

def add_mailchimp_subscriber(email, first_name=None):
    url = f"https://{settings.MAILCHIMP_SERVER_PREFIX}.api.mailchimp.com/3.0/lists/{settings.MAILCHIMP_LIST_ID}/members"
    
    data = {
        "email_address": email,
        "status": "subscribed",  # or "pending" if double opt-in is enabled
        "merge_fields": {
            "FNAME": first_name or "",
        },
    }

    response = requests.post(
        url,
        auth=("anystring", settings.MAILCHIMP_API_KEY),
        json=data
    )
    return response.status_code, response.json()

def remove_mailchimp_subscriber(email):
    subscriber_hash = hashlib.md5(email.lower().encode()).hexdigest()
    url = f"https://{settings.MAILCHIMP_SERVER_PREFIX}.api.mailchimp.com/3.0/lists/{settings.MAILCHIMP_LIST_ID}/members/{subscriber_hash}"
    
    response = requests.delete(
        url,
        auth=("anystring", settings.MAILCHIMP_API_KEY)
    )
    return response.status_code

def get_mailchimp_client():
    client = Client()
    client.set_config({
        "api_key": settings.MAILCHIMP_API_KEY,
        "server": settings.MAILCHIMP_SERVER_PREFIX,
    })
    return client

def subscribe_user_to_mailchimp(email, username, plan_name):
    client = get_mailchimp_client()
    try:
        client.lists.add_list_member(settings.MAILCHIMP_AUDIENCE_ID, {
            "email_address": email,
            "status": "subscribed",
            "merge_fields": {
                "FNAME": username,
                "PLAN": plan_name
            },
            "tags": [plan_name]
        })
    except ApiClientError as error:
        print(f"Mailchimp error: {error.text}")

def tag_mailchimp_user(email, tag_name):
    data_center = settings.MAILCHIMP_DC  # e.g. "us21"
    list_id = settings.MAILCHIMP_LIST_ID
    api_key = settings.MAILCHIMP_API_KEY

    member_id = hashlib.md5(email.encode('lower')).hexdigest()
    url = f'https://{data_center}.api.mailchimp.com/3.0/lists/{list_id}/members/{member_id}/tags'

    data = {
        "tags": [{"name": tag_name, "status": "active"}]
    }

    response = requests.post(url, auth=("anystring", api_key), json=data)
    return response.status_code == 204 or response.status_code == 200
