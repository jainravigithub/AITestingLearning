Feature: API health check for RESTful Booker

  Scenario: Verify API health endpoint
    Given the RESTful Booker API is available
    When a GET request is sent to the /ping endpoint
    Then the response status code should be 201
    And the response body should contain {"OK": "Created"}
