#!/usr/bin/env python3
"""
Latency Test Script for Avatar Speech-Video Synchronization

This script helps measure and diagnose latency issues between avatar speech and video.
Run this script while using the avatar to get real-time latency measurements.
"""

import time
import json
import requests
from datetime import datetime
import threading

class LatencyTester:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.client_id = None
        self.test_results = []
        
    def create_test_session(self):
        """Create a test session and get client ID"""
        try:
            response = requests.get(f"{self.base_url}/basic")
            if response.status_code == 200:
                # Extract client ID from the response
                # This is a simplified approach - in practice you'd need to parse the HTML
                print("Test session created. Please start the avatar session manually.")
                return True
            else:
                print(f"Failed to create test session: {response.status_code}")
                return False
        except Exception as e:
            print(f"Error creating test session: {e}")
            return False
    
    def measure_speech_latency(self, text="Hello world!"):
        """Measure the time between speech request and response"""
        if not self.client_id:
            print("No client ID available. Please start a session first.")
            return
            
        start_time = time.time()
        
        try:
            # Send speech request
            response = requests.post(
                f"{self.base_url}/api/speak",
                headers={
                    'ClientId': self.client_id,
                    'Content-Type': 'application/ssml+xml'
                },
                body=f'<speak version="1.0" xml:lang="en-US"><voice name="en-US-JennyMultilingualV2Neural">{text}</voice></speak>'
            )
            
            end_time = time.time()
            latency_ms = (end_time - start_time) * 1000
            
            if response.status_code == 200:
                print(f"Speech latency: {latency_ms:.1f}ms")
                self.test_results.append({
                    'timestamp': datetime.now().isoformat(),
                    'type': 'speech_request',
                    'latency_ms': latency_ms,
                    'text': text
                })
            else:
                print(f"Speech request failed: {response.status_code}")
                
        except Exception as e:
            print(f"Error measuring speech latency: {e}")
    
    def run_continuous_test(self, interval=5):
        """Run continuous latency tests"""
        print(f"Starting continuous latency test every {interval} seconds...")
        print("Press Ctrl+C to stop")
        
        try:
            while True:
                self.measure_speech_latency()
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\nTest stopped by user")
            self.print_summary()
    
    def print_summary(self):
        """Print test results summary"""
        if not self.test_results:
            print("No test results available")
            return
            
        print("\n=== Latency Test Summary ===")
        print(f"Total tests: {len(self.test_results)}")
        
        speech_tests = [r for r in self.test_results if r['type'] == 'speech_request']
        if speech_tests:
            latencies = [t['latency_ms'] for t in speech_tests]
            avg_latency = sum(latencies) / len(latencies)
            min_latency = min(latencies)
            max_latency = max(latencies)
            
            print(f"Speech latency - Avg: {avg_latency:.1f}ms, Min: {min_latency:.1f}ms, Max: {max_latency:.1f}ms")
        
        print("\nRecommendations:")
        if any(r['latency_ms'] > 100 for r in self.test_results):
            print("- High latency detected. Check network connection and server performance.")
        if any(r['latency_ms'] > 500 for r in self.test_results):
            print("- Very high latency detected. Consider optimizing video settings and WebRTC configuration.")
        
        print("\nFor video synchronization issues:")
        print("- Check browser console for WebRTC connection state")
        print("- Verify video element properties (currentTime, buffered)")
        print("- Monitor network latency to Azure services")
    
    def save_results(self, filename="latency_test_results.json"):
        """Save test results to file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.test_results, f, indent=2)
            print(f"Results saved to {filename}")
        except Exception as e:
            print(f"Error saving results: {e}")

def main():
    print("Avatar Speech-Video Latency Tester")
    print("==================================")
    
    tester = LatencyTester()
    
    print("\nOptions:")
    print("1. Run single latency test")
    print("2. Run continuous latency test")
    print("3. Print test summary")
    print("4. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                text = input("Enter text to speak (or press Enter for default): ").strip()
                if not text:
                    text = "Hello world!"
                tester.measure_speech_latency(text)
                
            elif choice == '2':
                interval = input("Enter test interval in seconds (default 5): ").strip()
                try:
                    interval = int(interval) if interval else 5
                except ValueError:
                    interval = 5
                tester.run_continuous_test(interval)
                
            elif choice == '3':
                tester.print_summary()
                
            elif choice == '4':
                print("Goodbye!")
                break
                
            else:
                print("Invalid choice. Please enter 1-4.")
                
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
