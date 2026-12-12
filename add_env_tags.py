import boto3

ec2_instance_mumbai = boto3.client('ec2', region_name="ap-south-1")

reservations = ec2_instance_mumbai.describe_instances()["Reservations"]

instance_id_list = []

for reservation in reservations:
    instances = reservation["Instances"]
    for instance in instances:
        instance_id_list.append(instance["InstanceId"]) 

ec2_instance_mumbai.create_tags(
    Resources=instance_id_list,
    Tags=[
        {
            'Key': 'environment',
            'Value': 'prod'
        },
    ]
)

ec2_instance_virginia = boto3.client('ec2', region_name="us-west-1")

reservations = ec2_instance_virginia.describe_instances()["Reservations"]

instance_id_list = []

for reservation in reservations:
    instances = reservation["Instances"]
    for instance in instances:
        instance_id_list.append(instance["InstanceId"]) 

ec2_instance_virginia.create_tags(
    Resources=instance_id_list,
    Tags=[
        {
            'Key': 'environment',
            'Value': 'dev'
        },
    ]
)