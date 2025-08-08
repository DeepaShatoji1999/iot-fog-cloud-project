package org.fog.test;

import org.fog.modules.AnomalyDetector;
import org.fog.modules.CloudLogger;

public class TrafficMonitorApp {
    public static void main(String[] args) {
        System.out.println("✅ Fog-based Traffic Monitoring Simulation Started.");

        // Simulate data from 3 IoT devices
        String[] simulatedTraffic = {
            "Device 1: packets=120, jitter=2ms",
            "Device 2: packets=450, jitter=9ms",
            "Device 3: packets=65, jitter=1ms"
        };

        for (String traffic : simulatedTraffic) {
            AnomalyDetector.process(traffic);
            CloudLogger.log("Analyzed → " + traffic);
        }

        System.out.println("✅ Simulation Completed.");
    }
}
