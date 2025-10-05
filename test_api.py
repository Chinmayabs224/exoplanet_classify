"""
Test script for the ExoClassify API
Run this after starting the Flask server to verify it's working
"""
import requests
import json

BASE_URL = "http://localhost:5000"

def test_classify_endpoint():
    """Test the /api/classify endpoint"""
    print("Testing /api/classify endpoint...")
    print("-" * 50)
    
    # Test case 1: Strong planet candidate
    test_data_1 = {
        "flux_drop_ppm": 1000,
        "koi_depth": 1000,
        "koi_duration": 3.0,
        "koi_impact": 0.2,
        "koi_fpflag_co": 0,
        "koi_model_snr": 35,
        "koi_srad": 1.0
    }
    
    print("\nTest 1: Strong planet candidate (Earth-like)")
    print(f"Input: {json.dumps(test_data_1, indent=2)}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/classify",
            json=test_data_1,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✓ Success!")
            print(f"Disposition: {result['disposition']}")
            print(f"Confidence: {result['confidence']}%")
            print(f"Recommendation: {result['recommendation']}")
            print(f"Important Features: {result['important_features']}")
        else:
            print(f"\n✗ Error: {response.status_code}")
            print(response.json())
    except Exception as e:
        print(f"\n✗ Connection Error: {e}")
        print("Make sure the Flask server is running!")
        return False
    
    # Test case 2: Weak signal (likely false positive)
    test_data_2 = {
        "flux_drop_ppm": 100,
        "koi_depth": 100,
        "koi_duration": 1.0,
        "koi_impact": 0.8,
        "koi_fpflag_co": 1,
        "koi_model_snr": 8,
        "koi_srad": 1.0
    }
    
    print("\n" + "=" * 50)
    print("\nTest 2: Weak signal (grazing, even-odd mismatch)")
    print(f"Input: {json.dumps(test_data_2, indent=2)}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/classify",
            json=test_data_2,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✓ Success!")
            print(f"Disposition: {result['disposition']}")
            print(f"Confidence: {result['confidence']}%")
            print(f"Recommendation: {result['recommendation']}")
        else:
            print(f"\n✗ Error: {response.status_code}")
            print(response.json())
    except Exception as e:
        print(f"\n✗ Connection Error: {e}")
        return False
    
    return True

def test_stats_endpoint():
    """Test the /api/stats endpoint"""
    print("\n" + "=" * 50)
    print("\nTesting /api/stats endpoint...")
    print("-" * 50)
    
    try:
        response = requests.get(f"{BASE_URL}/api/stats")
        
        if response.status_code == 200:
            stats = response.json()
            print(f"\n✓ Success!")
            print(f"Total Candidates: {stats.get('total_candidates', 'N/A')}")
            print(f"Confirmed Planets: {stats.get('confirmed_planets', 'N/A')}")
            print(f"False Positives: {stats.get('false_positives', 'N/A')}")
            print(f"Average Period: {stats.get('avg_period', 'N/A')} days")
        else:
            print(f"\n✗ Error: {response.status_code}")
            print(response.json())
    except Exception as e:
        print(f"\n✗ Connection Error: {e}")
        return False
    
    return True

def test_homepage():
    """Test if the homepage loads"""
    print("\n" + "=" * 50)
    print("\nTesting homepage...")
    print("-" * 50)
    
    try:
        response = requests.get(BASE_URL)
        
        if response.status_code == 200:
            print(f"\n✓ Success! Homepage is accessible")
            print(f"Content length: {len(response.text)} bytes")
        else:
            print(f"\n✗ Error: {response.status_code}")
    except Exception as e:
        print(f"\n✗ Connection Error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("=" * 50)
    print("ExoClassify API Test Suite")
    print("=" * 50)
    print(f"\nTesting server at: {BASE_URL}")
    print("Make sure the Flask server is running first!")
    print("\nStarting tests...\n")
    
    results = []
    results.append(("Homepage", test_homepage()))
    results.append(("Classify Endpoint", test_classify_endpoint()))
    results.append(("Stats Endpoint", test_stats_endpoint()))
    
    print("\n" + "=" * 50)
    print("Test Summary")
    print("=" * 50)
    
    for test_name, passed in results:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{test_name}: {status}")
    
    all_passed = all(result[1] for result in results)
    
    if all_passed:
        print("\n🎉 All tests passed!")
    else:
        print("\n⚠️  Some tests failed. Check the output above.")
