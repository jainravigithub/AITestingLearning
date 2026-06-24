Feature: Booking management for RESTful Booker

  Scenario: Create a booking with valid data
    Given the user provides valid booking details
    When a POST request is sent to the /booking endpoint
    Then the response status code should be 200
    And the response body should contain a bookingid

  Scenario: Create a booking with missing required fields
    Given the user omits required booking fields
    When a POST request is sent to the /booking endpoint
    Then the response status code should be 400
    And the response body should indicate the missing field error

  Scenario: Update a booking with authentication
    Given the user has a valid auth token and valid booking details
    When a PUT request is sent to the /booking/{bookingid} endpoint
    Then the response status code should be 200
    And the booking should be updated successfully

  Scenario: Delete a booking with authentication
    Given the user has a valid auth token and an existing booking
    When a DELETE request is sent to the /booking/{bookingid} endpoint
    Then the response status code should be 200 or 201
    And the booking should be deleted successfully

  Scenario: Retrieve a booking by valid ID
    Given a valid booking id exists
    When a GET request is sent to the /booking/{bookingid} endpoint
    Then the response status code should be 200
    And the response body should contain the booking details
