import boto3

ec2_client = boto3.client('ec2', region_name="eu-central-1")


# Creating VPC
new_vpc = ec2_client.create_vpc(
    CidrBlock="10.0.0.0/16"
)


vpc_id = new_vpc["Vpc"]["VpcId"]

ec2_client.create_tags(
    Resources=[
        vpc_id
    ],
    Tags=[
        {
            'Key': 'Name',
            'Value': 'New_VPC'
        },
    ]
)

# Creating Subnet
ec2_client.create_subnet(
    CidrBlock="10.0.1.0/24",
    VpcId = vpc_id
)

# Getting VPC information
all_vpcs = ec2_client.describe_vpcs()

vpcs = all_vpcs["Vpcs"]

for vpc in vpcs:
    print(vpc["VpcId"])
    cidr_block_association = vpc["CidrBlockAssociationSet"]
    for cidr in cidr_block_association:
        print(cidr["CidrBlock"])
