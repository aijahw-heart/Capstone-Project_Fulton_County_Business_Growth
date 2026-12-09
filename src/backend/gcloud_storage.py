from datetime import timedelta

from google.cloud import storage


def upload_file(bucket_name, object_name, file_obj):
    bucket = storage.Client().bucket(bucket_name)
    blob = bucket.blob(object_name)
    blob.upload_from_file(
        file_obj, rewind=True, content_type="text/csv"
    )
    return blob.name


def signed_download_url(bucket_name, object_name):
    bucket = storage.Client().bucket(bucket_name)
    blob = bucket.blob(object_name)
    if not blob.exists():
        return None
    return blob.generate_signed_url(
        version="v4",
        expiration=timedelta(minutes=15),
        method="GET",
    )
