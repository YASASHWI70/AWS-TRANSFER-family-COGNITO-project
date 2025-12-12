import boto3

def lambda_handler(event, context):
    username = event["username"]

    # Verify user exists in Cognito
    cognito = boto3.client('cognito-idp')
    
    # DynamoDB lookup
    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('TransferUsers')
    
    response = table.get_item(Key={'Username': username})
    
    if 'Item' not in response:
        raise Exception("User not found in DynamoDB")
    
    user = response['Item']

    return {
        "Role": user["Role"],
        "HomeDirectory": user["HomeDirectory"],
        "Policy": user["Policy"]
    }