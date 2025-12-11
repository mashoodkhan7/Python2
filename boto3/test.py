import boto3
from pprint import pprint


bucket_name='mashoodkhan-test123-bucket'
client = boto3.client("s3")

# response = client.create_bucket(
#    Bucket=bucket_name
# )

# print(response)

# acl=client.get_bucket_acl(
#     Bucket=bucket_name
# )
# print(acl)
# response = client.delete_bucket(
#     Bucket=bucket_name
# )

#GET ALL S3 Buckets

buckets_list=client.list_buckets()
pprint(buckets_list)

for name in buckets_list['Buckets']:
    print("Name : ",name['Name'])

