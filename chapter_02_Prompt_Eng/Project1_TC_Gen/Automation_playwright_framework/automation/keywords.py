"""
Keyword layer for RESTful Booker API automation
"""

import requests

from locators import BookerAPILocators, TestDataFields


class APIKeywords:
    def __init__(self):
        self.base_url = BookerAPILocators.BASE_URL
        self.session = requests.Session()
        self.last_response = None
        self.auth_token = None
        self.last_booking_id = None

    def _build_headers(self, content_type=True, auth=False):
        headers = {"Accept": BookerAPILocators.ACCEPT_HEADER}
        if content_type:
            headers["Content-Type"] = BookerAPILocators.CONTENT_TYPE
        if auth and self.auth_token:
            headers["Cookie"] = f"token={self.auth_token}"
        return headers

    def send_post_request(self, endpoint, payload):
        url = f"{self.base_url}{endpoint}"
        self.last_response = self.session.post(url, json=payload, headers=self._build_headers())
        return self.last_response

    def send_get_request(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        self.last_response = self.session.get(url, headers=self._build_headers(content_type=False))
        return self.last_response

    def send_put_request(self, endpoint, payload):
        url = f"{self.base_url}{endpoint}"
        self.last_response = self.session.put(url, json=payload, headers=self._build_headers(auth=True))
        return self.last_response

    def send_delete_request(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        self.last_response = self.session.delete(url, headers=self._build_headers(auth=True))
        return self.last_response

    def authenticate(self, username, password):
        payload = {TestDataFields.USERNAME: username, TestDataFields.PASSWORD: password}
        response = self.send_post_request(BookerAPILocators.AUTH_ENDPOINT, payload)
        if response.status_code == BookerAPILocators.SUCCESS_STATUS:
            try:
                self.auth_token = response.json().get(BookerAPILocators.RESPONSE_TOKEN)
            except Exception:
                self.auth_token = None
        return response

    def create_booking(self, booking_data):
        payload = {
            TestDataFields.FIRSTNAME: booking_data.get(TestDataFields.FIRSTNAME),
            TestDataFields.LASTNAME: booking_data.get(TestDataFields.LASTNAME),
            TestDataFields.TOTALPRICE: booking_data.get(TestDataFields.TOTALPRICE),
            TestDataFields.DEPOSITPAID: booking_data.get(TestDataFields.DEPOSITPAID),
            "bookingdates": {
                TestDataFields.CHECKIN: booking_data.get(TestDataFields.CHECKIN),
                TestDataFields.CHECKOUT: booking_data.get(TestDataFields.CHECKOUT)
            },
            TestDataFields.ADDITIONALNEEDS: booking_data.get(TestDataFields.ADDITIONALNEEDS)
        }
        response = self.send_post_request(BookerAPILocators.BOOKING_ENDPOINT, payload)
        if response.status_code in (BookerAPILocators.SUCCESS_STATUS, BookerAPILocators.CREATED_STATUS):
            try:
                self.last_booking_id = response.json().get(BookerAPILocators.RESPONSE_BOOKING_ID)
            except Exception:
                self.last_booking_id = None
        return response

    def get_booking(self, booking_id):
        endpoint = f"{BookerAPILocators.BOOKING_ENDPOINT}/{booking_id}"
        return self.send_get_request(endpoint)

    def update_booking(self, booking_id, booking_data):
        endpoint = f"{BookerAPILocators.BOOKING_ENDPOINT}/{booking_id}"
        payload = {
            TestDataFields.FIRSTNAME: booking_data.get(TestDataFields.FIRSTNAME),
            TestDataFields.LASTNAME: booking_data.get(TestDataFields.LASTNAME),
            TestDataFields.TOTALPRICE: booking_data.get(TestDataFields.TOTALPRICE),
            TestDataFields.DEPOSITPAID: booking_data.get(TestDataFields.DEPOSITPAID),
            "bookingdates": {
                TestDataFields.CHECKIN: booking_data.get(TestDataFields.CHECKIN),
                TestDataFields.CHECKOUT: booking_data.get(TestDataFields.CHECKOUT)
            },
            TestDataFields.ADDITIONALNEEDS: booking_data.get(TestDataFields.ADDITIONALNEEDS)
        }
        return self.send_put_request(endpoint, payload)

    def delete_booking(self, booking_id):
        endpoint = f"{BookerAPILocators.BOOKING_ENDPOINT}/{booking_id}"
        return self.send_delete_request(endpoint)

    def verify_response_status(self, expected_status):
        if not self.last_response:
            return False
        return self.last_response.status_code == expected_status

    def get_response_json(self):
        if not self.last_response:
            return None
        try:
            return self.last_response.json()
        except Exception:
            return None
