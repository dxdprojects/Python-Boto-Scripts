import boto3
import schedule

ec2_client = boto3.client('ec2')

def volume_backup():
    volumes = ec2_client.describe_volumes(
        Filters=[
        {
            'Name': 'tag:Name',
            'Values': [
                'prod',
            ]
        }
    ],
    )["Volumes"]
    for volume in volumes:
        ec2_client.create_snapshot(
            VolumeId=volume["VolumeId"]
        )

schedule.every().day.do(volume_backup)

while True:
    schedule.run_pending()