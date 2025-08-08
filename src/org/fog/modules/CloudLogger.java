package org.fog.modules;

import java.io.FileWriter;
import java.io.IOException;

public class CloudLogger {
    public static void log(String processedData) {
        System.out.println("☁️ [Cloud] Logging: " + processedData);
        try (FileWriter writer = new FileWriter("output.txt", true)) {
            writer.write(processedData + "\n");
        } catch (IOException e) {
            System.out.println("❌ Error writing to output.txt: " + e.getMessage());
        }
    }
}
