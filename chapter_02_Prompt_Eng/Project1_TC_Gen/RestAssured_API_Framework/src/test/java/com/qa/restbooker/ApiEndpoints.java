package com.qa.restbooker;

public final class ApiEndpoints {
    public static final String BASE_URI = "https://restful-booker.herokuapp.com";
    public static final String PING = "/ping";
    public static final String AUTH = "/auth";
    public static final String BOOKING = "/booking";
    public static final String BOOKING_BY_ID = "/booking/%d";

    private ApiEndpoints() {
        // prevent instantiation
    }
}
