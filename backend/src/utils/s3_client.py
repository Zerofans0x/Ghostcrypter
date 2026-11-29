from minio import Minio
from src.config import Config

def get_minio_client():
    return Minio(
        Config.MINIO_ENDPOINT,
        access_key=Config.MINIO_ACCESS_KEY,
        secret_key=Config.MINIO_SECRET_KEY,
        secure=Config.MINIO_SECURE
    )

def upload_file(client, bucket, filename, file_data, length, content_type):
    client.put_object(
        bucket_name=bucket,
        object_name=filename,
        data=file_data,
        length=length,
        content_type=content_type
    )
    
def download_file(client, bucket, object_name):
    return client.get_object(bucket_name=bucket, object_name=object_name)

def get_presigned_url(client, bucket, object_name):
    from datetime import timedelta
    url = client.presigned_get_object(bucket, object_name, expires=timedelta(minutes=60))
    return url
