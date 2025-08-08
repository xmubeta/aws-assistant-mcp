# AWS Lambda Triggers: Explanation and Examples

AWS Lambda triggers are events or conditions that cause a Lambda function to execute. These triggers can originate from various AWS services or custom sources, enabling serverless architectures where functions respond to real-time changes or events. Below are key concepts and examples of AWS Lambda triggers.

## Types of Lambda Triggers

### 1. **AWS IoT Triggers**
AWS IoT can trigger Lambda functions when messages are sent from IoT devices. For example, a greenhouse sensor sending moisture data can invoke a Lambda function to process or store the data.

**Example:**
```json
{
    "row": "10",
    "pos": "23",
    "moisture": "75"
}
```

**Configuration:**
- Use the AWS IoT Rules Engine to define rules that trigger Lambda functions.
- Grant AWS IoT permission to invoke the Lambda function using the `add-permission` command:
  ```bash
  aws lambda add-permission --function-name my-function --statement-id iot-events --action "lambda:InvokeFunction" --principal iot.amazonaws.com
  ```

**Source:** [Using AWS Lambda with AWS IoT](https://docs.aws.amazon.com/lambda/latest/dg/services-iot.html)

---

### 2. **DynamoDB Streams Triggers**
DynamoDB Streams can trigger Lambda functions when data in a DynamoDB table is modified. This is useful for building applications that react to changes in the database.

**Example:**
- A mobile gaming app updates a `GameScores` table. A Lambda function can post a congratulatory message on social media when the `TopScore` attribute is updated.

**Configuration:**
- Enable DynamoDB Streams on the table.
- Associate the stream ARN with a Lambda function.
- Lambda polls the stream and invokes the function synchronously.

**Note:**
- Subscribing more than two Lambda functions to the same stream may cause read throttling.

**Source:** [DynamoDB Streams and AWS Lambda Triggers](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.Lambda.html)

---

### 3. **Amazon S3 Triggers**
Amazon S3 can trigger Lambda functions when objects are uploaded, modified, or deleted in a bucket. This is commonly used for processing files or updating metadata.

**Example:**
A Lambda function logs the content type of an uploaded file:

**Code Snippet (Go):**
```go
package main

import (
	"context"
	"log"

	"github.com/aws/aws-lambda-go/events"
	"github.com/aws/aws-lambda-go/lambda"
	"github.com/aws/aws-sdk-go-v2/config"
	"github.com/aws/aws-sdk-go-v2/service/s3"
)

func handler(ctx context.Context, s3Event events.S3Event) error {
	sdkConfig, err := config.LoadDefaultConfig(ctx)
	if err != nil {
		log.Printf("failed to load default config: %s", err)
		return err
	}
	s3Client := s3.NewFromConfig(sdkConfig)

	for _, record := range s3Event.Records {
		bucket := record.S3.Bucket.Name
		key := record.S3.Object.URLDecodedKey
		headOutput, err := s3Client.HeadObject(ctx, &s3.HeadObjectInput{
			Bucket: &bucket,
			Key:    &key,
		})
		if err != nil {
			log.Printf("error getting head of object %s/%s: %s", bucket, key, err)
			return err
		}
		log.Printf("successfully retrieved %s/%s of type %s", bucket, key, *headOutput.ContentType)
	}

	return nil
}

func main() {
	lambda.Start(handler)
}
```

**Source:** [Invoke a Lambda function from an Amazon S3 trigger](https://docs.aws.amazon.com/lambda/latest/dg/example_serverless_S3_Lambda_section.html)

---

## Key Considerations
- **Permissions:** Ensure the triggering service has permission to invoke the Lambda function.
- **Retries:** Lambda retries failed invocations for asynchronous triggers (like AWS IoT).
- **Performance:** Keep Lambda functions short-lived for high-velocity streams.

By leveraging these triggers, you can build responsive, event-driven applications on AWS.