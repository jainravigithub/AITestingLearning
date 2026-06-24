package com.qa.restbooker;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;

import java.io.IOException;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;
import java.util.Map;

public class TestDataReader {
    private static final ObjectMapper objectMapper = new ObjectMapper();

    public static JsonNode readJsonFile(String resourcePath) {
        try (InputStream inputStream = TestDataReader.class.getClassLoader().getResourceAsStream(resourcePath)) {
            if (inputStream == null) {
                throw new IllegalStateException("Test data file not found: " + resourcePath);
            }
            return objectMapper.readTree(inputStream);
        } catch (IOException e) {
            throw new RuntimeException("Unable to load test data: " + resourcePath, e);
        }
    }

    public static List<Map<String, Object>> getDataArray(String resourcePath, String arrayName) {
        JsonNode root = readJsonFile(resourcePath);
        JsonNode arrayNode = root.path(arrayName);
        List<Map<String, Object>> output = new ArrayList<>();
        if (arrayNode.isArray()) {
            Iterator<JsonNode> iterator = arrayNode.elements();
            while (iterator.hasNext()) {
                output.add(objectMapper.convertValue(iterator.next(), Map.class));
            }
        }
        return output;
    }
}
