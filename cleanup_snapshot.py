import boto3
from operator import itemgetter
import schedule

ec2_client = boto3.client('ec2')

def cleanup_snapshot():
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
        snapshots = ec2_client.describe_snapshots(
                OwnerIds=[
                    'self'
                ],
                Filters=[
            {
              'Name': 'volume-id',
             'Values': [
                  volume["VolumeId"],
                ]
            },
        ]
            )
        sorted_snapshots = sorted(snapshots['Snapshots'], key=itemgetter('StartTime'), reverse=True)
        
        for snapshot in sorted_snapshots:
            print(snapshot["StartTime"])
        
        for snapshot in sorted_snapshots[2:]:
            ec2_client.delete_snapshot(
                SnapshotId=snapshot['SnapshotId']
            )

# schedule.every().day.do(cleanup_snapshot)

# while True:
#     schedule.run_pending()