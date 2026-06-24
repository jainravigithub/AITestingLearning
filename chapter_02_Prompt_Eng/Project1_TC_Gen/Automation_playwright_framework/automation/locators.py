"""
Locators and centralized API definitions for RESTful Booker
"""

class BookerAPILocators:
    BASE_URL = "https://restful-booker.herokuapp.com"
    BOOKING_ENDPOINT = "/booking"
    AUTH_ENDPOINT = "/auth"
    PING_ENDPOINT = "/ping"

    CONTENT_TYPE = "application/json"
    ACCEPT_HEADER = "application/json"

    RESPONSE_BOOKING_ID = "bookingid"
    RESPONSE_TOKEN = "token"
    RESPONSE_REASON = "reason"

    SUCCESS_STATUS = 200
    CREATED_STATUS = 201
    BAD_REQUEST_STATUS = 400
    UNAUTHORIZED_STATUS = 401
    FORBIDDEN_STATUS = 403
    NOT_FOUND_STATUS = 404


class TestDataFields:
    FIRSTNAME = "firstname"
    LASTNAME = "lastname"
    TOTALPRICE = "totalprice"
    DEPOSITPAID = "depositpaid"
    CHECKIN = "checkin"
    CHECKOUT = "checkout"
    ADDITIONALNEEDS = "additionalneeds"
    USERNAME = "username"
    PASSWORD = "password"
    BOOKINGID = "bookingid"
