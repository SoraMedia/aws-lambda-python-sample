import json

# AWS Lambdaのエントリーポイントとなる関数
def lambda_handler(event, context):
    # ToDo Implement your code here
    return {
        'statusCode': 200,
        'body': json.dumps('Hello World!')
    }