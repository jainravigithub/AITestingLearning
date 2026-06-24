package com.qa.restbooker;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.node.ObjectNode;
import io.restassured.response.Response;
import org.testng.Assert;
import org.testng.annotations.BeforeClass;
import org.testng.annotations.DataProvider;
import org.testng.annotations.Listeners;
import org.testng.annotations.Test;

import java.util.Iterator;
import java.util.List;
import java.util.Map;

@Listeners({com.qa.restbooker.report.TestListener.class})
public class BookingApiTests {
    private ApiKeywords keywords;

    @BeforeClass
    public void setUp() {
        keywords = new ApiKeywords();
    }

    @Test(description = "Health check should return HTTP 201 and OK payload")
    public void verifyPingEndpoint() {
        Response response = keywords.get(ApiEndpoints.PING);
        Assert.assertEquals(response.getStatusCode(), 201, "Expected status code 201 for ping endpoint");
        Assert.assertEquals(response.jsonPath().getString("OK"), "Created", "Expected response body to contain OK=Created");
    }

    @Test(dataProvider = "authScenarios")
    public void verifyAuthScenarios(Map<String, Object> scenario) {
        ObjectNode body = com.fasterxml.jackson.databind.node.JsonNodeFactory.instance.objectNode();
        if (scenario.containsKey("username")) {
            body.put("username", String.valueOf(scenario.get("username")));
        }
        if (scenario.containsKey("password")) {
            body.put("password", String.valueOf(scenario.get("password")));
        }

        Response response = keywords.post(ApiEndpoints.AUTH, body);
        Assert.assertEquals(response.getStatusCode(), Integer.parseInt(String.valueOf(scenario.get("expectedStatus"))), "Auth endpoint did not return expected status");

        boolean expectToken = Boolean.parseBoolean(String.valueOf(scenario.get("expectToken")));
        if (expectToken) {
            Assert.assertTrue(response.jsonPath().getString("token") != null && !response.jsonPath().getString("token").isBlank(), "Expected a non-empty token");
        } else {
            Assert.assertTrue(response.jsonPath().get("token") == null || response.jsonPath().getString("token").isBlank(), "Expected no valid token for invalid credentials");
        }
    }

    @DataProvider(name = "authScenarios")
    public Object[][] authScenarios() {
        List<Map<String, Object>> testData = TestDataReader.getDataArray("testdata/booking-test-data.json", "auth");
        Object[][] data = new Object[testData.size()][1];
        for (int i = 0; i < testData.size(); i++) {
            data[i][0] = testData.get(i);
        }
        return data;
    }

    @Test(description = "Retrieve all booking IDs with HTTP 200")
    public void verifyGetAllBookingIds() {
        Response response = keywords.get(ApiEndpoints.BOOKING);
        Assert.assertEquals(response.getStatusCode(), 200, "Expected status code 200 for booking list request");
        Assert.assertTrue(response.jsonPath().getList("bookingid").size() >= 0, "Expected bookingid list to be present");
    }

    @Test(dataProvider = "searchBookingIds")
    public void verifyBookingSearchWithQuery(Map<String, Object> scenario) {
        String query = String.format("%s=%s", scenario.get("queryName"), scenario.get("queryValue"));
        Response response = keywords.get(ApiEndpoints.BOOKING, query);
        Assert.assertEquals(response.getStatusCode(), Integer.parseInt(String.valueOf(scenario.get("expectedStatus"))), "Unexpected status code for search scenario");
        Assert.assertNotNull(response.getBody().asString(), "Response body should not be null");
        Assert.assertTrue(response.jsonPath().getList("bookingid").size() >= 0, "Expected bookingid list to be present");
    }

    @DataProvider(name = "searchBookingIds")
    public Object[][] searchBookingIds() {
        List<Map<String, Object>> testData = TestDataReader.getDataArray("testdata/booking-test-data.json", "bookingSearch");
        Object[][] data = new Object[testData.size()][1];
        for (int i = 0; i < testData.size(); i++) {
            data[i][0] = testData.get(i);
        }
        return data;
    }

    @Test(description = "Create booking and verify response contains bookingid")
    public void verifyCreateBooking() {
        JsonNode body = TestDataReader.readJsonFile("testdata/booking-test-data.json").path("createBookingPayload");
        Response response = keywords.post(ApiEndpoints.BOOKING, body);
        Assert.assertEquals(response.getStatusCode(), 200, "Expected 200 on create booking");
        Assert.assertTrue(response.jsonPath().getInt("bookingid") > 0, "Expected a positive bookingid in create response");
    }
}
