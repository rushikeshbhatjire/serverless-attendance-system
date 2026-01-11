import boto3
from datetime import datetime

rekognition = boto3.client('rekognition')
dynamodb = boto3.resource('dynamodb')

EMP_TABLE = dynamodb.Table('employees')
ATT_TABLE = dynamodb.Table('attendance')
COLLECTION_ID = 'attendance-collection'

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    response = rekognition.search_faces_by_image(
        CollectionId=COLLECTION_ID,
        Image={'S3Object': {'Bucket': bucket, 'Name': key}},
        FaceMatchThreshold=80,
        MaxFaces=1
    )

    timestamp = datetime.utcnow().isoformat()

    if response['FaceMatches']:
        face_id = response['FaceMatches'][0]['Face']['FaceId']

        emp = EMP_TABLE.scan(
            FilterExpression="face_id = :f",
            ExpressionAttributeValues={":f": face_id}
        )

        if emp['Items']:
            emp_id = emp['Items'][0]['employee_id']
            status = 'PRESENT'
        else:
            emp_id = 'UNKNOWN'
            status = 'NO_EMPLOYEE'
    else:
        emp_id = 'UNKNOWN'
        status = 'NO_MATCH'

    ATT_TABLE.put_item(
        Item={
            'employee_id': emp_id,
            'timestamp': timestamp,
            'status': status
        }
    )

    return {"message": "attendance processed"}
