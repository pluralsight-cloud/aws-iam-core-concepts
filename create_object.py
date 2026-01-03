import boto3
import uuid
from datetime import datetime, timezone

s3_client = boto3.client('s3')
BUCKET_NAME = "REPLACE_ME_WITH_BUCKET_NAME"
KEY_PREFIX = "lambdaobjects/"


def lambda_handler(event, context):
    object_key = KEY_PREFIX + str(uuid.uuid4())
    current_time_utc = datetime.now(timezone.utc).isoformat()
    object_body = f"Object created at: {current_time_utc}"
    s3_client.put_object(
        Bucket=BUCKET_NAME,
        Key=object_key,
        Body=object_body,
        ContentType='text/plain'
    )
    print(f"Created object '{object_key}' in bucket '{BUCKET_NAME}'")
    return {
        'statusCode': 200,
        'body': f'Created S3 object: s3://{BUCKET_NAME}/{object_key}',
        'objectKey': object_key,
        'content': object_body
    }
