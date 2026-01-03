# Commands for aws-iam-core-concepts

Check the version of the AWS CLI:

`aws --version`

Configure the AWS CLI with long term credentials:

`aws configure`

Generate temporary credentials for the CLI by logging into the AWS Console:

`aws login`

Check which user or role credentials are currently in use:

`aws sts get-caller-identity`

List IAM Users:

`aws iam list-users`

Create an S3 bucket called "fernando-iam-bucket-demo" (you will need to change the name to a unique name):

`aws s3 mb s3://fernando-iam-bucket-demo`

List the buckets in your AWS accounts:

`aws s3 ls`

Copy a file from a specific S3 bucket to your device (replace the name of the bucket and files):

`aws s3 cp s3://BUCKET_NAME/file-name-in-s3.png file-name-and-location-locally.png`
