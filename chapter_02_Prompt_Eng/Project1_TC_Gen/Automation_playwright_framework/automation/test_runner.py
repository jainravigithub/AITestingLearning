"""
Test runner for RESTful Booker API keyword-driven automation.
"""

import json
import time
from datetime import datetime

from keywords import APIKeywords
from locators import BookerAPILocators


class TestResult:
    def __init__(self, test_name):
        self.test_name = test_name
        self.status = "Not Executed"
        self.duration = 0
        self.error_message = ""
        self.actual_result = ""
        self.start_time = None
        self.end_time = None

    def start(self):
        self.start_time = time.time()

    def end(self):
        self.end_time = time.time()
        self.duration = round(self.end_time - self.start_time, 2)

    def to_dict(self):
        return {
            "test_name": self.test_name,
            "status": self.status,
            "duration": self.duration,
            "error_message": self.error_message,
            "actual_result": self.actual_result
        }


class TestRunner:
    def __init__(self, test_data_file):
        self.test_data_file = test_data_file
        self.test_data = self._load_test_data()
        self.keywords = APIKeywords()
        self.results = []

    def _load_test_data(self):
        try:
            with open(self.test_data_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            raise RuntimeError(f"Unable to load test data: {e}")

    def execute_all_tests(self):
        self.test_create_booking_with_valid_data()
        self.test_create_booking_missing_fields()
        self.test_create_booking_invalid_type()
        self.test_retrieve_booking_valid_id()
        self.test_retrieve_booking_invalid_id()
        self.test_update_booking_with_auth()
        self.test_update_booking_without_auth()
        self.test_delete_booking_with_auth()
        self.test_auth_valid_credentials()
        self.test_auth_invalid_credentials()
        return self.results

    def test_create_booking_with_valid_data(self):
        result = TestResult("TC_001: Create booking with valid data")
        result.start()
        try:
            booking_data = self.test_data["bookings"]["valid_booking_1"]
            response = self.keywords.create_booking(booking_data)
            result.actual_result = f"Status: {response.status_code}"
            if response.status_code == BookerAPILocators.SUCCESS_STATUS:
                body = response.json()
                if BookerAPILocators.RESPONSE_BOOKING_ID in body:
                    result.status = "Pass"
                    result.actual_result = f"Booking ID: {body[BookerAPILocators.RESPONSE_BOOKING_ID]}"
                else:
                    result.status = "Fail"
                    result.error_message = "Booking response missing bookingid"
            else:
                result.status = "Fail"
                result.error_message = f"Expected 200, got {response.status_code}"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)

    def test_create_booking_missing_fields(self):
        result = TestResult("TC_002: Create booking with missing required fields")
        result.start()
        try:
            booking_data = self.test_data["bookings"]["invalid_booking_missing_firstname"]
            response = self.keywords.create_booking(booking_data)
            result.actual_result = f"Status: {response.status_code}"
            if response.status_code == BookerAPILocators.BAD_REQUEST_STATUS:
                result.status = "Pass"
            else:
                result.status = "Fail"
                result.error_message = f"Expected 400, got {response.status_code}"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)

    def test_create_booking_invalid_type(self):
        result = TestResult("TC_003: Create booking with invalid data type")
        result.start()
        try:
            booking_data = self.test_data["bookings"]["invalid_booking_invalid_totalprice_type"]
            response = self.keywords.create_booking(booking_data)
            result.actual_result = f"Status: {response.status_code}"
            if response.status_code == BookerAPILocators.BAD_REQUEST_STATUS:
                result.status = "Pass"
            else:
                result.status = "Fail"
                result.error_message = f"Expected 400, got {response.status_code}"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)

    def test_retrieve_booking_valid_id(self):
        result = TestResult("TC_004: Retrieve booking by valid booking ID")
        result.start()
        try:
            booking_data = self.test_data["bookings"]["valid_booking_2"]
            create_response = self.keywords.create_booking(booking_data)
            if create_response.status_code == BookerAPILocators.SUCCESS_STATUS:
                booking_id = create_response.json().get(BookerAPILocators.RESPONSE_BOOKING_ID)
                response = self.keywords.get_booking(booking_id)
                result.actual_result = f"Status: {response.status_code}"
                if response.status_code == BookerAPILocators.SUCCESS_STATUS:
                    result.status = "Pass"
                else:
                    result.status = "Fail"
                    result.error_message = f"Expected 200, got {response.status_code}"
            else:
                result.status = "Fail"
                result.error_message = "Unable to create booking for retrieval"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)

    def test_retrieve_booking_invalid_id(self):
        result = TestResult("TC_005: Retrieve booking with invalid booking ID")
        result.start()
        try:
            invalid_id = self.test_data.get("invalid_booking_id", 999999)
            response = self.keywords.get_booking(invalid_id)
            result.actual_result = f"Status: {response.status_code}"
            if response.status_code == BookerAPILocators.NOT_FOUND_STATUS:
                result.status = "Pass"
            else:
                result.status = "Fail"
                result.error_message = f"Expected 404, got {response.status_code}"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)

    def test_update_booking_with_auth(self):
        result = TestResult("TC_006: Update booking with valid data and authentication token")
        result.start()
        try:
            auth_data = self.test_data["auth_credentials"]["valid"]
            auth_response = self.keywords.authenticate(auth_data["username"], auth_data["password"])
            if auth_response.status_code == BookerAPILocators.SUCCESS_STATUS:
                booking_data = self.test_data["bookings"]["valid_booking_1"]
                create_response = self.keywords.create_booking(booking_data)
                if create_response.status_code == BookerAPILocators.SUCCESS_STATUS:
                    booking_id = create_response.json().get(BookerAPILocators.RESPONSE_BOOKING_ID)
                    update_data = self.test_data["bookings"]["valid_booking_2"]
                    response = self.keywords.update_booking(booking_id, update_data)
                    result.actual_result = f"Status: {response.status_code}"
                    if response.status_code == BookerAPILocators.SUCCESS_STATUS:
                        result.status = "Pass"
                    else:
                        result.status = "Fail"
                        result.error_message = f"Expected 200, got {response.status_code}"
                else:
                    result.status = "Fail"
                    result.error_message = "Failed to create booking before update"
            else:
                result.status = "Fail"
                result.error_message = f"Authentication failed with status {auth_response.status_code}"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)

    def test_update_booking_without_auth(self):
        result = TestResult("TC_007: Update booking without authentication token")
        result.start()
        try:
            booking_data = self.test_data["bookings"]["valid_booking_1"]
            create_response = self.keywords.create_booking(booking_data)
            if create_response.status_code == BookerAPILocators.SUCCESS_STATUS:
                booking_id = create_response.json().get(BookerAPILocators.RESPONSE_BOOKING_ID)
                self.keywords.auth_token = None
                response = self.keywords.update_booking(booking_id, self.test_data["bookings"]["valid_booking_2"])
                result.actual_result = f"Status: {response.status_code}"
                if response.status_code in (BookerAPILocators.UNAUTHORIZED_STATUS, BookerAPILocators.FORBIDDEN_STATUS):
                    result.status = "Pass"
                else:
                    result.status = "Fail"
                    result.error_message = f"Expected 401 or 403, got {response.status_code}"
            else:
                result.status = "Fail"
                result.error_message = "Failed to create booking before update"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)

    def test_delete_booking_with_auth(self):
        result = TestResult("TC_008: Delete booking with valid authentication token")
        result.start()
        try:
            auth_data = self.test_data["auth_credentials"]["valid"]
            auth_response = self.keywords.authenticate(auth_data["username"], auth_data["password"])
            if auth_response.status_code == BookerAPILocators.SUCCESS_STATUS:
                booking_data = self.test_data["bookings"]["valid_booking_1"]
                create_response = self.keywords.create_booking(booking_data)
                if create_response.status_code == BookerAPILocators.SUCCESS_STATUS:
                    booking_id = create_response.json().get(BookerAPILocators.RESPONSE_BOOKING_ID)
                    response = self.keywords.delete_booking(booking_id)
                    result.actual_result = f"Status: {response.status_code}"
                    if response.status_code in (BookerAPILocators.SUCCESS_STATUS, BookerAPILocators.CREATED_STATUS):
                        result.status = "Pass"
                    else:
                        result.status = "Fail"
                        result.error_message = f"Expected 200 or 201, got {response.status_code}"
                else:
                    result.status = "Fail"
                    result.error_message = "Failed to create booking before delete"
            else:
                result.status = "Fail"
                result.error_message = f"Authentication failed with status {auth_response.status_code}"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)

    def test_auth_valid_credentials(self):
        result = TestResult("TC_009: Generate auth token with valid credentials")
        result.start()
        try:
            auth_data = self.test_data["auth_credentials"]["valid"]
            response = self.keywords.authenticate(auth_data["username"], auth_data["password"])
            result.actual_result = f"Status: {response.status_code}"
            if response.status_code == BookerAPILocators.SUCCESS_STATUS and response.json().get(BookerAPILocators.RESPONSE_TOKEN):
                result.status = "Pass"
            else:
                result.status = "Fail"
                result.error_message = f"Expected valid token, got status {response.status_code}"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)

    def test_auth_invalid_credentials(self):
        result = TestResult("TC_010: Generate auth token with invalid credentials")
        result.start()
        try:
            auth_data = self.test_data["auth_credentials"]["invalid"]
            response = self.keywords.authenticate(auth_data["username"], auth_data["password"])
            result.actual_result = f"Status: {response.status_code}"
            if response.status_code in (BookerAPILocators.UNAUTHORIZED_STATUS, BookerAPILocators.BAD_REQUEST_STATUS):
                result.status = "Pass"
            else:
                result.status = "Fail"
                result.error_message = f"Expected 401 or 400, got {response.status_code}"
        except Exception as e:
            result.status = "Fail"
            result.error_message = str(e)
        result.end()
        self.results.append(result)
