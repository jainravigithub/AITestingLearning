Feature: RESTful Booker authentication

  Scenario: Generate auth token with valid credentials
    Given the user provides a valid username and password
    When a POST request is sent to the /auth endpoint
    Then the response status code should be 200
    And the response body should contain a token

  Scenario: Generate auth token with invalid credentials
    Given the user provides an invalid username or password
    When a POST request is sent to the /auth endpoint
    Then the response status code should be 401 or 400
    And the response body should indicate authentication failure
