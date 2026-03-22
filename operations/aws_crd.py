import os
import boto3

dynamodb = boto3.resource(
    'dynamodb',
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_REGION", "us-east-1")
)
table = dynamodb.Table('Records')

def create(record):
    table.put_item(Item=record.model_dump())
    return {"status": "success", "db": "aws", "operation": "create"}

def read(item_id):
    return table.get_item(Key={'id': item_id}).get('Item', {})

def update(record):
    table.update_item(
        Key={'id': record.id},
        UpdateExpression="set #n=:n, #d=:d",
        ExpressionAttributeNames={'#n': 'name', '#d': 'data'},
        ExpressionAttributeValues={':n': record.name, ':d': record.data}
    )
    return {"status": "success", "db": "aws", "operation": "update"}

def delete(item_id):
    table.delete_item(Key={'id': item_id})
    return {"status": "success", "db": "aws", "operation": "delete"}