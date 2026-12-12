import boto3

client = boto3.client('eks')

eks_clusters = client.list_clusters()["clusters"]

for cluster in eks_clusters:
    cluster_info = client.describe_cluster(
        name=cluster
    )["cluster"]
    print(f"Cluster {cluster_info['name']} is {cluster_info['status']}")
    print(f"Cluster endpoint: {cluster_info['endpoint']}")
    print(f"Cluster version: {cluster_info['version']}")

