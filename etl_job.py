import boto3

def run_etl():
    print("Running ETL job...")
    s3 = boto3.client("s3")
    s3.put_object(Bucket="your-bucket", Key="output.txt", Body="ETL output")
    print("Uploaded to S3.")

if __name__ == "__main__":
    run_etl()
