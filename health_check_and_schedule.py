import boto3
import schedule

ec2_client = boto3.client('ec2')

reservations = ec2_client.describe_instances()

# print(instances["Reservations"])

# instance_ids = []

# for reservation in reservations["Reservations"]:
#     for instance in reservation["Instances"]:
#         # instance_ids.append(instance['InstanceId'])
#         print(f"Instance state of {instance['InstanceId']} is {instance['State']['Name']}")

# instance_status = ec2_client.describe_instance_status(
#     InstanceIds=instance_ids
# )

# for status in instance_status["InstanceStatuses"]:
#     print(f"Instance status of {status['InstanceId']} is {status['InstanceStatus']['Status']}")

def check_instance_status():
    statuses = ec2_client.describe_instance_status(
        IncludeAllInstances=True
    )
    for status in statuses["InstanceStatuses"]:
        ins_status = status["InstanceStatus"]["Status"]
        sys_status = status["SystemStatus"]["Status"]
        ins_state = status["InstanceState"]["Name"]
        print(f"Instance {status['InstanceId']} instance state is {ins_state} instance status is {ins_status} and system status is {sys_status}")
    print("###############\n")

schedule.every(5).seconds.do(check_instance_status)

while True:
    schedule.run_pending()