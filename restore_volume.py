import boto3
from operator import itemgetter

ec2_client = boto3.client('ec2')

instance_id = "i-05d0b34d5a1acf7e5"

volumes = ec2_client.describe_volumes(
    Filters=[
        {
            'Name': 'attachment.instance-id',
            'Values': [
                instance_id
            ]
        },
    ],
)

instance_volume = volumes["Volumes"][0]

# print(instance_volume)

snapshots = ec2_client.describe_snapshots(
    Filters=[
        {
            'Name': 'volume-id',
            'Values': [
                instance_volume["VolumeId"]
            ]
        },
    ]
)["Snapshots"]

# print(snapshots)

sorted_snapshots = sorted(snapshots, key=itemgetter('StartTime'), reverse=True)[0]

print(sorted_snapshots["StartTime"])

new_volume = ec2_client.create_volume(
    AvailabilityZone='ap-south-1b',
    SnapshotId=sorted_snapshots["SnapshotId"],
    TagSpecifications=[
        {
            'ResourceType': 'volume',
            'Tags': [
                {
                    'Key': 'Name',
                    'Value': 'prod'
                },
            ]
        },
    ],
)

volume_id = new_volume["VolumeId"]

waiter = ec2_client.get_waiter('volume_available')
waiter.wait(VolumeIds=[volume_id])

ec2_client.attach_volume(
    Device="/dev/sdf",
    InstanceId=instance_id,
    VolumeId=volume_id
)