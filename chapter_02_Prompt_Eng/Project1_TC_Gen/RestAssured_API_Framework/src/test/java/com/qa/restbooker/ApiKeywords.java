package com.qa.restbooker;

import io.restassured.http.ContentType;
import io.restassured.response.Response;

import static io.restassured.RestAssured.given;

public class ApiKeywords {
    public ApiKeywords() {
        io.restassured.RestAssured.baseURI = ApiEndpoints.BASE_URI;
    }

    public Response get(String path) {
        return given()
            .contentType(ContentType.JSON)
            .when()
            .get(path)
            .then()
            .extract()
            .response();
    }

    public Response get(String path, String query) {
        String[] parts = query.split("=", 2);
        String name = parts.length > 0 ? parts[0] : "";
        String value = parts.length > 1 ? parts[1] : "";
        return given()
            .contentType(ContentType.JSON)
            .queryParam(name, value)
            .when()
            .get(path)
            .then()
            .extract()
            .response();
    }

    public Response post(String path, Object body) {
        return given()
            .contentType(ContentType.JSON)
            .body(body)
            .when()
            .post(path)
            .then()
            .extract()
            .response();
    }

    public Response put(String path, String token, Object body) {
        return given()
            .contentType(ContentType.JSON)
            .header("Cookie", "token=" + token)
            .body(body)
            .when()
            .put(path)
            .then()
            .extract()
            .response();
    }

    public Response patch(String path, String token, Object body) {
        return given()
            .contentType(ContentType.JSON)
            .header("Cookie", "token=" + token)
            .body(body)
            .when()
            .patch(path)
            .then()
            .extract()
            .response();
    }

    public Response delete(String path, String token) {
        return given()
            .contentType(ContentType.JSON)
            .header("Cookie", "token=" + token)
            .when()
            .delete(path)
            .then()
            .extract()
            .response();
    }
}
