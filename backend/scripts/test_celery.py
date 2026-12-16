import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.config import Config
import redis
from celery import Celery

def main():
    print("🔍 Testing Service Connections")
    print("=" * 50)
    
    # 1. Test Redis
    print("\n📍 Redis Connection:")
    try:
        r = redis.Redis(
            host='localhost',
            port=6379,
            db=0,
            decode_responses=True
        )
        r.ping()
        print("✅ Redis: CONNECTED")
        
        # Test storing/retrieving a value
        r.set("test_key", "test_value")
        val = r.get("test_key")
        print(f"   Test value: {val}")
        r.delete("test_key")
        
    except Exception as e:
        print(f"❌ Redis: FAILED ({e})")
    
    # 2. Test Celery
    print("\n📍 Celery Worker:")
    
    # Create a simple test task
    from celery import shared_task
    
    @shared_task
    def hello_task():
        return "Hello from Celery!"
    
    try:
        result = hello_task.delay()
        print(f"   Task ID: {result.id}")
        print(f"   Task Status: {result.status}")
        print(f"   Task Result: {result.result}")
        print("✅ Celery: WORKING")
    except Exception as e:
        print(f"❌ Celery: FAILED ({e})")
    
    # 3. Test MinIO
    print("\n📍 MinIO Storage:")
    try:
        from src.utils.s3_client import get_minio_client
        client = get_minio_client()
        buckets = [b.name for b in client.list_buckets()]
        print(f"✅ MinIO: CONNECTED")
        print(f"   Buckets: {buckets if buckets else '(none)'}")
    except Exception as e:
        print(f"❌ MinIO: FAILED ({e})")
    
    print("\n" + "=" * 50)
    print("✅ Service Check Complete!")

if __name__ == "__main__":
    main()
