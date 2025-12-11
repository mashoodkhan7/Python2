import boto3
import time
from mypy_boto3_ec2.client import EC2Client

def get_instance_details(region):
    ec2: EC2Client = boto3.client("ec2", region_name=region)
    instances = ec2.describe_instances()
    instance_details=[]
    for reservation in instances['Reservations']:
        for instance in reservation['Instances']:
            instance_id=instance['InstanceId']
            for tags in instance['Tags']:
                if tags['Key']=='env':
                    get_name=tags['Value']
                    break
            instance_details.append((instance_id,get_name))
    return instance_details
            
def stop_instances():
    instance_details = get_instance_details("us-east-2")
    for instance_id, env in instance_details:
        print(f"Instance ID: {instance_id}, Environment : {env}")
        if "Dev" in env:
            id=instance_id
            ec2: EC2Client = boto3.client("ec2", region_name="us-east-2")
            
            ec2.start_instances(InstanceIds=[instance_id])

def stop_instances():
    instance_details = get_instance_details("us-east-2")
    for instance_id, env in instance_details:
        print(f"Instance ID: {instance_id}, Environment : {env}")
        if "Dev" in env:
            id=instance_id
            ec2: EC2Client = boto3.client("ec2", region_name="us-east-2")
            ec2.stop_instances(InstanceIds=[instance_id])

       
      
        