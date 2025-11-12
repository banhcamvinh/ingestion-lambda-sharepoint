import boto3
import urllib.parse
import json

s3 = boto3.client('s3')
TARGET_BUCKET = 'vinhbc-lab'
TARGET_ROOT_KEY = 'vinhbc-lab-sharepoint-destination'

def lambda_handler(event, context):
    print("Event:", event)

    for record in event['Records']:
        source_bucket = record['s3']['bucket']['name']
        source_key = urllib.parse.unquote_plus(record['s3']['object']['key'])

        print(source_bucket)
        print(source_key)

        parts = source_key.split("/")
        # Skip invalid keys
        if len(parts) < 3:
            print(f"⚠️ Skipping because key is too short: {source_key}")
            continue

        desired_path = "/".join(parts[2:])
        if not desired_path or desired_path.endswith("/"):
            print(f"⚠️ Skipping folder or empty key: {source_key}")
            continue


        desired_path = "/".join(source_key.split("/")[2:])
        print(desired_path)

        destination_key = TARGET_ROOT_KEY + "/" + desired_path
        
        print(f"Copying from {source_key} to {destination_key}")
        
        # Copy the object (overwrite if exists)
        s3.copy_object(
            Bucket=source_bucket,
            CopySource={'Bucket': TARGET_BUCKET, 'Key': source_key},
            Key=destination_key
        )

        # Optional: delete the original job_id file to save space
        # s3.delete_object(Bucket=source_bucket, Key=source_key)
        
        print(f"✅ File overwritten to {destination_key}")
   
    return {'status': 'done'}
