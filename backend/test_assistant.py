#!/usr/bin/env python3
"""
Test script for ERP Smart Assistant
Run this to verify all components are working correctly
"""

import requests
import json
import time
import sys
from typing import Dict, Any

class ERPAssistantTester:
    def __init__(self, api_url: str = "http://localhost:8000"):
        self.api_url = api_url
        self.passed = 0
        self.failed = 0
        
    def test_health(self) -> bool:
        """Test health endpoint"""
        print("\n[TEST 1] Health Check")
        print("-" * 50)
        try:
            response = requests.get(f"{self.api_url}/health", timeout=5)
            if response.status_code == 200:
                data = response.json()
                print(f"✓ Status: {data['status']}")
                print(f"✓ Initialized: {data['initialized']}")
                self.passed += 1
                return True
            else:
                print(f"✗ Unexpected status code: {response.status_code}")
                self.failed += 1
                return False
        except Exception as e:
            print(f"✗ Error: {e}")
            self.failed += 1
            return False
    
    def test_info(self) -> bool:
        """Test system info endpoint"""
        print("\n[TEST 2] System Info")
        print("-" * 50)
        try:
            response = requests.get(f"{self.api_url}/api/info", timeout=5)
            if response.status_code == 200:
                data = response.json()
                print(f"✓ System: {data['system_name']}")
                print(f"✓ Version: {data['version']}")
                print(f"✓ LLM Model: {data['llm_model']}")
                print(f"✓ Vector DB: {data['vector_db']}")
                self.passed += 1
                return True
            else:
                print(f"✗ Unexpected status code: {response.status_code}")
                self.failed += 1
                return False
        except Exception as e:
            print(f"✗ Error: {e}")
            self.failed += 1
            return False
    
    def test_chat_simple(self) -> bool:
        """Test basic chat functionality"""
        print("\n[TEST 3] Simple Chat Query")
        print("-" * 50)
        try:
            payload = {
                "question": "Tính năng xuất hóa đơn ở đâu?",
                "top_k": 3
            }
            
            response = requests.post(
                f"{self.api_url}/api/chat",
                json=payload,
                timeout=15
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✓ Question: {data['question']}")
                print(f"✓ Answer: {data['answer'][:100]}...")
                print(f"✓ Sources found: {len(data['sources'])}")
                self.passed += 1
                return True
            else:
                print(f"✗ Unexpected status code: {response.status_code}")
                if response.text:
                    print(f"  Response: {response.text[:200]}")
                self.failed += 1
                return False
        except Exception as e:
            print(f"✗ Error: {e}")
            self.failed += 1
            return False
    
    def test_chat_vietnamese(self) -> bool:
        """Test Vietnamese language support"""
        print("\n[TEST 4] Vietnamese Language Test")
        print("-" * 50)
        try:
            queries = [
                "Làm sao để nhập kho không?",
                "Báo cáo tồn kho ở đâu trong hệ thống mới?",
                "Tôi muốn tạo phiếu chi, cần làm gì?"
            ]
            
            for query in queries:
                payload = {
                    "question": query,
                    "top_k": 3
                }
                
                response = requests.post(
                    f"{self.api_url}/api/chat",
                    json=payload,
                    timeout=15
                )
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"✓ Query: {query[:50]}...")
                    print(f"  Answer: {data['answer'][:80]}...")
                else:
                    print(f"✗ Failed for: {query}")
                    self.failed += 1
                    return False
            
            self.passed += 1
            return True
        except Exception as e:
            print(f"✗ Error: {e}")
            self.failed += 1
            return False
    
    def test_chat_with_sources(self) -> bool:
        """Test that sources are returned correctly"""
        print("\n[TEST 5] Source Attribution")
        print("-" * 50)
        try:
            payload = {
                "question": "Hóa đơn bán hàng?",
                "top_k": 5
            }
            
            response = requests.post(
                f"{self.api_url}/api/chat",
                json=payload,
                timeout=15
            )
            
            if response.status_code == 200:
                data = response.json()
                sources = data.get('sources', [])
                
                if len(sources) > 0:
                    print(f"✓ Found {len(sources)} sources")
                    for idx, source in enumerate(sources[:2]):
                        payload = source.get('payload', {})
                        print(f"\n  Source {idx+1}:")
                        print(f"    - Source: {payload.get('source')}")
                        print(f"    - Legacy: {payload.get('legacy_name')}")
                        print(f"    - Path: {payload.get('erp_path')}")
                        print(f"    - Score: {source.get('score', 0):.2%}")
                    self.passed += 1
                    return True
                else:
                    print(f"✗ No sources found")
                    self.failed += 1
                    return False
            else:
                print(f"✗ Unexpected status code: {response.status_code}")
                self.failed += 1
                return False
        except Exception as e:
            print(f"✗ Error: {e}")
            self.failed += 1
            return False
    
    def test_initialize(self) -> bool:
        """Test system reinitialization"""
        print("\n[TEST 6] System Reinitialization")
        print("-" * 50)
        try:
            payload = {"force_reload": False}
            
            response = requests.post(
                f"{self.api_url}/api/initialize",
                json=payload,
                timeout=15
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✓ Status: {data['status']}")
                print(f"✓ Message: {data['message']}")
                self.passed += 1
                return True
            else:
                print(f"✗ Unexpected status code: {response.status_code}")
                self.failed += 1
                return False
        except Exception as e:
            print(f"✗ Error: {e}")
            self.failed += 1
            return False
    
    def test_performance(self) -> bool:
        """Test response time"""
        print("\n[TEST 7] Performance Test")
        print("-" * 50)
        try:
            payload = {
                "question": "Xuất báo cáo bán hàng?",
                "top_k": 5
            }
            
            start_time = time.time()
            response = requests.post(
                f"{self.api_url}/api/chat",
                json=payload,
                timeout=20
            )
            elapsed = time.time() - start_time
            
            if response.status_code == 200:
                print(f"✓ Response time: {elapsed:.2f}s")
                
                if elapsed < 5:
                    print("✓ Performance: Excellent")
                    self.passed += 1
                    return True
                elif elapsed < 10:
                    print("✓ Performance: Good")
                    self.passed += 1
                    return True
                else:
                    print("⚠ Performance: Slow (> 10s)")
                    self.passed += 1
                    return True
            else:
                print(f"✗ Failed: {response.status_code}")
                self.failed += 1
                return False
        except Exception as e:
            print(f"✗ Error: {e}")
            self.failed += 1
            return False
    
    def run_all_tests(self):
        """Run all tests"""
        print("\n" + "="*50)
        print("ERP SMART ASSISTANT - TEST SUITE")
        print("="*50)
        
        self.test_health()
        self.test_info()
        self.test_chat_simple()
        self.test_chat_vietnamese()
        self.test_chat_with_sources()
        self.test_initialize()
        self.test_performance()
        
        # Summary
        print("\n" + "="*50)
        print("TEST SUMMARY")
        print("="*50)
        total = self.passed + self.failed
        print(f"✓ Passed: {self.passed}/{total}")
        print(f"✗ Failed: {self.failed}/{total}")
        
        if self.failed == 0:
            print("\n✓✓✓ All tests passed! System is ready! ✓✓✓\n")
            return True
        else:
            print("\n✗✗✗ Some tests failed. Check the configuration. ✗✗✗\n")
            return False

if __name__ == "__main__":
    # Default API URL
    api_url = "http://localhost:8000"
    
    # Allow custom URL via command line
    if len(sys.argv) > 1:
        api_url = sys.argv[1]
    
    print(f"Testing API at: {api_url}")
    
    tester = ERPAssistantTester(api_url)
    success = tester.run_all_tests()
    
    sys.exit(0 if success else 1)
