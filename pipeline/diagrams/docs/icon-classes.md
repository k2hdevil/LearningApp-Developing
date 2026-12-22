# 아이콘 클래스 참고 (diagrams 0.25.1)

`diagrams.aws.<분류>` 의 클래스 이름입니다. 이 과정에서 쓰는 서비스 이름이 들어간 것만 모았습니다. `from diagrams.aws.<분류> import <클래스>`로 불러 `s.node(클래스, 한국어, 영어)`에 넣습니다.
같은 서비스에 클래스가 여럿이면(예: S3 / S3 버킷 / S3 객체) **그림의 의미에 맞는 것을 고르고 렌더한 PNG에서 아이콘이 비어 보이거나 다른 서비스로 보이지 않는지 확인**합니다.

## analytics

`GlueCrawlers`, `Kinesis`, `KinesisDataAnalytics`, `KinesisDataFirehose`, `KinesisDataStreams`, `KinesisVideoStreams`

## compute

`EC2`, `EC2Ami`, `EC2AutoScaling`, `EC2ContainerRegistry`, `EC2ContainerRegistryImage`, `EC2ContainerRegistryRegistry`, `EC2ElasticIpAddress`, `EC2ImageBuilder`, `EC2Instance`, `EC2Instances`, `EC2Rescue`, `EC2SpotInstance`, `ECR`, `ECS`, `EKS`, `Fargate`, `Lambda`, `LambdaFunction`

## database

`Aurora`, `AuroraInstance`, `Dynamodb`, `DynamodbAttribute`, `DynamodbAttributes`, `DynamodbDax`, `DynamodbGSI`, `DynamodbGlobalSecondaryIndex`, `DynamodbItem`, `DynamodbItems`, `DynamodbStreams`, `DynamodbTable`, `ElastiCache`, `Elasticache`, `ElasticacheCacheNode`, `ElasticacheForMemcached`, `ElasticacheForRedis`, `RDS`, `RDSInstance`, `RDSMariadbInstance`, `RDSMysqlInstance`, `RDSOnVmware`, `RDSOracleInstance`, `RDSPostgresqlInstance`, `RDSSqlServerInstance`

## devtools

`Cloud9`, `Cloud9Resource`, `Codebuild`, `Codecommit`, `Codedeploy`, `Codepipeline`, `XRay`

## general

`Client`, `GenericDatabase`, `GenericSamlToken`, `InternetAlt1`, `InternetAlt2`, `InternetGateway`, `MobileClient`, `SamlToken`, `Users`

## integration

`Appsync`, `ConsoleMobileApplication`, `Eventbridge`, `EventbridgeCustomEventBusResource`, `EventbridgeDefaultEventBusResource`, `EventbridgeEvent`, `EventbridgePipes`, `EventbridgeRule`, `EventbridgeSaasPartnerEventBusResource`, `EventbridgeScheduler`, `EventbridgeSchema`, `SNS`, `SQS`, `SimpleNotificationServiceSns`, `SimpleNotificationServiceSnsEmailNotification`, `SimpleNotificationServiceSnsHttpNotification`, `SimpleNotificationServiceSnsTopic`, `SimpleQueueServiceSqs`, `SimpleQueueServiceSqsMessage`, `SimpleQueueServiceSqsQueue`, `StepFunctions`

## iot

`InternetOfThings`, `IotLambda`

## management

`Cloudformation`, `CloudformationChangeSet`, `CloudformationStack`, `CloudformationTemplate`, `Cloudtrail`, `Cloudwatch`, `CloudwatchAlarm`, `CloudwatchEventEventBased`, `CloudwatchEventTimeBased`, `CloudwatchLogs`, `CloudwatchRule`, `Config`, `SystemsManager`, `SystemsManagerAppConfig`, `SystemsManagerAutomation`, `SystemsManagerDocuments`, `SystemsManagerInventory`, `SystemsManagerMaintenanceWindows`, `SystemsManagerOpscenter`, `SystemsManagerParameterStore`, `SystemsManagerPatchManager`, `SystemsManagerRunCommand`, `SystemsManagerStateManager`

## media

`KinesisVideoStreams`

## migration

`Snowmobile`

## ml

`Bedrock`, `Polly`, `Rekognition`, `RekognitionImage`, `RekognitionVideo`, `Sagemaker`, `SagemakerGroundTruth`, `SagemakerModel`, `SagemakerNotebook`, `SagemakerTrainingJob`, `Textract`

## mobile

`APIGateway`, `APIGatewayEndpoint`, `Amplify`, `Appsync`, `Mobile`

## network

`ALB`, `APIGateway`, `APIGatewayEndpoint`, `ClientVpn`, `CloudFront`, `CloudFrontDownloadDistribution`, `CloudFrontEdgeLocation`, `CloudFrontStreamingDistribution`, `ELB`, `ElbApplicationLoadBalancer`, `ElbClassicLoadBalancer`, `ElbNetworkLoadBalancer`, `InternetGateway`, `Route53`, `Route53HostedZone`, `VPC`, `VPCCustomerGateway`, `VPCElasticNetworkAdapter`, `VPCElasticNetworkInterface`, `VPCFlowLogs`, `VPCPeering`, `VPCRouter`, `VPCTrafficMirroring`

## security

`Cognito`, `IAM`, `IAMAWSSts`, `IAMAccessAnalyzer`, `IAMPermissions`, `IAMRole`, `IdentityAndAccessManagementIam`, `IdentityAndAccessManagementIamAWSSts`, `IdentityAndAccessManagementIamAWSStsAlternate`, `IdentityAndAccessManagementIamAccessAnalyzer`, `IdentityAndAccessManagementIamAddOn`, `IdentityAndAccessManagementIamDataEncryptionKey`, `IdentityAndAccessManagementIamEncryptedData`, `IdentityAndAccessManagementIamLongTermSecurityCredential`, `IdentityAndAccessManagementIamMfaToken`, `IdentityAndAccessManagementIamPermissions`, `IdentityAndAccessManagementIamRole`, `IdentityAndAccessManagementIamTemporarySecurityCredential`, `KMS`, `SecretsManager`

## storage

`S3`, `S3AccessPoints`, `S3Glacier`, `S3GlacierArchive`, `S3GlacierVault`, `S3ObjectLambdaAccessPoints`, `SimpleStorageServiceS3`, `SimpleStorageServiceS3Bucket`, `SimpleStorageServiceS3BucketWithObjects`, `SimpleStorageServiceS3Object`, `Snowmobile`

